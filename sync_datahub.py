"""a-stock-quark 增量同步脚本 / Incremental sync client for the a-stock-quark dataset on Quark Drive.

Reads the shared folder's manifest.json via the official Quark CLI, downloads
only new or changed files strictly under 50 MB, verifies SHA256 with atomic
rename and retry on mismatch, and never deletes local files outside the manifest.

The share URL may carry the passcode (`...?pwd=b9dp`); `--passcode` overrides it.
`--prefix` (repeatable) limits the sync to matching manifest paths, e.g.
`--prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path
from typing import Callable, Iterable
from urllib.parse import parse_qs, urlsplit, urlunsplit

MAX_AUTO_DOWNLOAD_BYTES = 50_000_000  # strictly < 50 MB
PAGE_SIZE = 50  # entries per share-detail page


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def split_share_url(url: str) -> tuple[str, str]:
    """Return (url without query, passcode from ?pwd= or "")."""
    parts = urlsplit(url)
    pwd = (parse_qs(parts.query).get("pwd") or [""])[0]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", "")), pwd


def normalize_prefixes(prefixes: Iterable[str] | None) -> tuple[str, ...]:
    return tuple(p.replace("\\", "/").lstrip("./") for p in (prefixes or ()) if p and p.strip())


def path_selected(rel_path: str, prefixes: tuple[str, ...]) -> bool:
    """True when no prefix is given or the path starts with one of them."""
    return not prefixes or rel_path.startswith(prefixes)


def dir_may_contain(rel_dir: str, prefixes: tuple[str, ...]) -> bool:
    """True when a directory can hold selected files (used to prune the remote walk)."""
    if not prefixes:
        return True
    d = rel_dir.rstrip("/") + "/"
    return any(p.startswith(d) or d.startswith(p if p.endswith("/") else p + "/") for p in prefixes)


class QuarkShareClient:
    """Thin wrapper around the official quark-drive CLI for share browsing & download."""

    def __init__(self, cli_path: str, share_url: str, passcode: str = "", session_id: str = "datahub-sync",
                 prefixes: Iterable[str] | None = None):
        self.cli_path = cli_path
        self.share_url, url_pwd = split_share_url(share_url)
        self.passcode = passcode or url_pwd
        self.session_id = session_id
        self.prefixes = normalize_prefixes(prefixes)

    def _share_args(self) -> list[str]:
        # The CLI only honours the passcode for sub-folders when it is part of the URL.
        if self.passcode:
            return ["share-detail", "--url", f"{self.share_url}?pwd={self.passcode}", "--passcode", self.passcode]
        return ["share-detail", "--url", self.share_url]

    def _run(self, args: list[str], attempts: int = 3) -> dict:
        cmd = ["node", self.cli_path, *args, "--session-id", self.session_id, "--session-input", "sync datahub"]
        for attempt in range(1, attempts + 1):
            proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            lines = [ln.strip() for ln in (proc.stdout or "").splitlines() if ln.strip().startswith("{")]
            for ln in reversed(lines):
                try:
                    obj = json.loads(ln)
                    if obj.get("type") == "result":
                        return obj
                except json.JSONDecodeError:
                    continue
            if attempt < attempts:  # the CLI occasionally exits without printing a result
                time.sleep(2 * attempt)
        raise RuntimeError(f"Quark CLI returned no result JSON: {(proc.stdout or '')[:200]} {(proc.stderr or '')[:200]}")

    def list_share_tree(self) -> dict[str, dict]:
        """Recursively map relative POSIX paths -> {fid, size, updated_at} in the shared folder."""
        root_res = self._run(self._share_args())
        if root_res.get("code") != 0:
            raise RuntimeError(f"share-detail failed: {root_res}")
        top_files = root_res.get("data", {}).get("files", [])
        if not top_files:
            return {}
        root_dir_fid = top_files[0]["fid"]
        index: dict[str, dict] = {}
        self._walk(root_dir_fid, "", index)
        return index

    def _list_dir(self, pdir_fid: str) -> list[dict]:
        """All entries of one shared folder; the CLI returns one page at a time."""
        items: dict[str, dict] = {}
        page = 1
        while True:
            res = self._run([*self._share_args(), "--pdir-fid", pdir_fid,
                             "--page", str(page), "--size", str(PAGE_SIZE)])
            if res.get("code") != 0:
                raise RuntimeError(f"share-detail failed for pdir={pdir_fid} page={page}: {res}")
            files = res.get("data", {}).get("files", [])
            before = len(items)
            items.update((it["fid"], it) for it in files)
            if len(files) < PAGE_SIZE or len(items) == before:
                return list(items.values())
            page += 1

    def _walk(self, pdir_fid: str, prefix: str, index: dict[str, dict]) -> None:
        for it in self._list_dir(pdir_fid):
            rel = f"{prefix}/{it['filename']}" if prefix else it["filename"]
            if it.get("file_type") == "0":
                if dir_may_contain(rel, self.prefixes):
                    self._walk(it["fid"], rel, index)
            else:
                index[rel] = {
                    "fid": it["fid"],
                    "size": int(it.get("size", 0)),
                    "updated_at": int(it.get("updated_at", 0)),
                }

    def download_to_temp(self, fid: str, temp_dir: Path, expected_name: str) -> Path:
        temp_dir.mkdir(parents=True, exist_ok=True)
        res = self._run(["download", "--fid", fid, "--output-dir", str(temp_dir), "--overwrite"])
        if res.get("code") != 0:
            raise RuntimeError(f"download failed for fid={fid}: {res}")
        out_fp = temp_dir / expected_name
        if not out_fp.exists():
            fp_str = res.get("data", {}).get("filePath")
            if fp_str and Path(fp_str).exists():
                return Path(fp_str)
            raise FileNotFoundError(f"Downloaded file not found at {out_fp}")
        return out_fp


def sync_from_manifest(
    local_root: Path,
    manifest: dict,
    remote_index: dict[str, dict],
    download_fn: Callable[[str, Path, str], Path],
    max_bytes: int = MAX_AUTO_DOWNLOAD_BYTES,
    max_retries: int = 2,
    retry_delay_s: float = 2.0,
    prefixes: Iterable[str] | None = None,
) -> dict:
    """Sync files listed in `manifest` into `local_root`.

    - Downloads only new or changed files strictly < `max_bytes`.
    - Verifies SHA256 against manifest before atomic rename into final path.
    - Retries on SHA256 mismatch up to `max_retries` times.
    - Never deletes any local files that are not in the manifest.
    - With `prefixes`, only manifest paths starting with one of them are synced.
    """
    selected = normalize_prefixes(prefixes)
    local_root.mkdir(parents=True, exist_ok=True)
    tmp_dir = local_root / ".sync_tmp"
    summary = {
        "downloaded": [],
        "skipped_up_to_date": [],
        "skipped_over_50mb": [],
        "skipped_missing_remote": [],
        "failed_checksum": [],
        "not_selected": 0,
    }

    for entry in manifest.get("files", []):
        rel_path = entry["path"]
        if not path_selected(rel_path, selected):
            summary["not_selected"] += 1
            continue
        expected_size = int(entry["size"])
        expected_sha = entry["sha256"].lower()
        dest = local_root / Path(rel_path)

        if expected_size >= max_bytes:
            if not (dest.exists() and dest.stat().st_size == expected_size):
                summary["skipped_over_50mb"].append(rel_path)
            else:
                summary["skipped_up_to_date"].append(rel_path)
            continue

        # Check if already present and matching SHA256
        if dest.exists() and dest.stat().st_size == expected_size:
            if sha256_file(dest) == expected_sha:
                summary["skipped_up_to_date"].append(rel_path)
                continue

        remote_meta = remote_index.get(rel_path)
        if not remote_meta:
            summary["skipped_missing_remote"].append(rel_path)
            continue

        ok = False
        for attempt in range(max_retries + 1):
            downloaded_tmp = download_fn(remote_meta["fid"], tmp_dir, dest.name)
            actual_sha = sha256_file(downloaded_tmp)
            if actual_sha == expected_sha:
                dest.parent.mkdir(parents=True, exist_ok=True)
                os.replace(downloaded_tmp, dest)
                summary["downloaded"].append(rel_path)
                ok = True
                break
            downloaded_tmp.unlink(missing_ok=True)
            if attempt < max_retries and retry_delay_s > 0:
                time.sleep(retry_delay_s)

        if not ok:
            summary["failed_checksum"].append(rel_path)

    if tmp_dir.exists():
        try:
            tmp_dir.rmdir()
        except OSError:
            pass
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="a-stock-quark 增量同步：只下载新增或更新的文件，并逐个校验 SHA256 / Incremental sync for the a-stock-quark dataset")
    parser.add_argument("--cli", required=True, help="Path to official quark-drive.cjs")
    parser.add_argument("--share-url", required=True,
                        help="Quark public share URL; may include the passcode as ?pwd=XXXX")
    parser.add_argument("--passcode", default="", help="Extraction code (overrides ?pwd= in the URL)")
    parser.add_argument("--prefix", action="append", default=[],
                        help="Only sync manifest paths starting with this prefix (repeatable), "
                             "e.g. stock/1d/ or reference/trade_calendar.parquet")
    parser.add_argument("--local-dir", type=Path, required=True, help="Local destination root")
    args = parser.parse_args()

    client = QuarkShareClient(args.cli, args.share_url, args.passcode, prefixes=args.prefix)
    remote_index = client.list_share_tree()
    if "manifest.json" not in remote_index:
        raise SystemExit("ERROR: manifest.json not found in shared folder")

    args.local_dir.mkdir(parents=True, exist_ok=True)
    tmp_dir = args.local_dir / ".sync_tmp"
    manifest_tmp = client.download_to_temp(remote_index["manifest.json"]["fid"], tmp_dir, "manifest.json")
    manifest = json.loads(manifest_tmp.read_text(encoding="utf-8"))
    os.replace(manifest_tmp, args.local_dir / "manifest.json")

    res = sync_from_manifest(
        local_root=args.local_dir,
        manifest=manifest,
        remote_index=remote_index,
        download_fn=client.download_to_temp,
        prefixes=args.prefix,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if res["failed_checksum"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
