"""End-user incremental sync client for Quark-hosted A-share datahub.

Reads the shared folder's manifest.json via the official Quark CLI, downloads
only new or changed files strictly under 50 MB, verifies SHA256 with atomic
rename and retry on mismatch, and never deletes local files outside the manifest.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path
from typing import Callable

MAX_AUTO_DOWNLOAD_BYTES = 50_000_000  # strictly < 50 MB


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class QuarkShareClient:
    """Thin wrapper around the official quark-drive CLI for share browsing & download."""

    def __init__(self, cli_path: str, share_url: str, passcode: str = "", session_id: str = "datahub-sync"):
        self.cli_path = cli_path
        self.share_url = share_url
        self.passcode = passcode
        self.session_id = session_id

    def _run(self, args: list[str]) -> dict:
        cmd = ["node", self.cli_path, *args, "--session-id", self.session_id, "--session-input", "sync datahub"]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        lines = [ln.strip() for ln in (proc.stdout or "").splitlines() if ln.strip().startswith("{")]
        for ln in reversed(lines):
            try:
                obj = json.loads(ln)
                if obj.get("type") == "result":
                    return obj
            except json.JSONDecodeError:
                continue
        raise RuntimeError(f"Quark CLI returned no result JSON: {proc.stdout[:200]} {proc.stderr[:200]}")

    def list_share_tree(self) -> dict[str, dict]:
        """Recursively map relative POSIX paths -> {fid, size, updated_at} in the shared folder."""
        root_res = self._run(["share-detail", "--url", self.share_url])
        if root_res.get("code") != 0:
            raise RuntimeError(f"share-detail failed: {root_res}")
        top_files = root_res.get("data", {}).get("files", [])
        if not top_files:
            return {}
        root_dir_fid = top_files[0]["fid"]
        index: dict[str, dict] = {}
        self._walk(root_dir_fid, "", index)
        return index

    def _walk(self, pdir_fid: str, prefix: str, index: dict[str, dict]) -> None:
        res = self._run(["share-detail", "--url", self.share_url, "--pdir-fid", pdir_fid])
        if res.get("code") != 0:
            raise RuntimeError(f"share-detail failed for pdir={pdir_fid}: {res}")
        for it in res.get("data", {}).get("files", []):
            rel = f"{prefix}/{it['filename']}" if prefix else it["filename"]
            if it.get("file_type") == "0":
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
) -> dict:
    """Sync files listed in `manifest` into `local_root`.

    - Downloads only new or changed files strictly < `max_bytes`.
    - Verifies SHA256 against manifest before atomic rename into final path.
    - Retries on SHA256 mismatch up to `max_retries` times.
    - Never deletes any local files that are not in the manifest.
    """
    local_root.mkdir(parents=True, exist_ok=True)
    tmp_dir = local_root / ".sync_tmp"
    summary = {
        "downloaded": [],
        "skipped_up_to_date": [],
        "skipped_over_50mb": [],
        "skipped_missing_remote": [],
        "failed_checksum": [],
    }

    for entry in manifest.get("files", []):
        rel_path = entry["path"]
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
    parser = argparse.ArgumentParser(description="Sync Quark-hosted A-share datahub incrementally")
    parser.add_argument("--cli", required=True, help="Path to official quark-drive.cjs")
    parser.add_argument("--share-url", required=True, help="Quark public share URL")
    parser.add_argument("--passcode", default="", help="Extraction code (if any)")
    parser.add_argument("--local-dir", type=Path, required=True, help="Local destination root")
    args = parser.parse_args()

    client = QuarkShareClient(args.cli, args.share_url, args.passcode)
    remote_index = client.list_share_tree()
    if "manifest.json" not in remote_index:
        raise SystemExit("ERROR: manifest.json not found in shared folder")

    tmp_dir = args.local_dir / ".sync_tmp"
    manifest_tmp = client.download_to_temp(remote_index["manifest.json"]["fid"], tmp_dir, "manifest.json")
    manifest = json.loads(manifest_tmp.read_text(encoding="utf-8"))
    os.replace(manifest_tmp, args.local_dir / "manifest.json")

    res = sync_from_manifest(
        local_root=args.local_dir,
        manifest=manifest,
        remote_index=remote_index,
        download_fn=client.download_to_temp,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if res["failed_checksum"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
