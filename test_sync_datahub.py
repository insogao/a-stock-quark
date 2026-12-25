"""Unit tests for sync_datahub.py using a fake manifest and mock downloader."""
from __future__ import annotations

import hashlib
from pathlib import Path

from sync_datahub import sync_from_manifest


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def test_sync_downloads_new_and_changed_skips_unchanged_and_over50mb_preserves_extra(tmp_path: Path) -> None:
    local_root = tmp_path / "local_hub"
    local_root.mkdir()

    # Pre-existing local file NOT in manifest -> must NEVER be deleted
    extra_local = local_root / "my_custom_notes.txt"
    extra_local.write_text("keep me", encoding="utf-8")

    # Pre-existing up-to-date file -> should be skipped
    up_to_date_bytes = b"already-synced-chunk"
    up_to_date_path = local_root / "stock/1m/2026/2026-10.part-00.parquet"
    up_to_date_path.parent.mkdir(parents=True, exist_ok=True)
    up_to_date_path.write_bytes(up_to_date_bytes)

    # Pre-existing stale current-month chunk -> should be re-downloaded & replaced atomically
    stale_path = local_root / "stock/1m/2026/2026-12.part-02.parquet"
    stale_path.write_bytes(b"old-current-chunk")
    fresh_current_bytes = b"updated-current-chunk-with-new-day"

    # Brand new file -> should be downloaded
    new_bytes = b"new-reference-suspensions"

    manifest = {
        "version": "v_test",
        "files": [
            {
                "path": "stock/1m/2026/2026-10.part-00.parquet",
                "size": len(up_to_date_bytes),
                "sha256": _sha(up_to_date_bytes),
            },
            {
                "path": "stock/1m/2026/2026-12.part-02.parquet",
                "size": len(fresh_current_bytes),
                "sha256": _sha(fresh_current_bytes),
            },
            {
                "path": "reference/suspensions.parquet",
                "size": len(new_bytes),
                "sha256": _sha(new_bytes),
            },
            {
                "path": "stock/1m/2025/oversized-example.parquet",
                "size": 4_000_000_000,  # > 50 MB -> must be skipped by auto-sync
                "sha256": "0" * 64,
            },
        ],
    }

    remote_blobs = {
        "fid_current": fresh_current_bytes,
        "fid_new": new_bytes,
        "fid_hist": b"unused",
    }
    remote_index = {
        "stock/1m/2026/2026-12.part-02.parquet": {"fid": "fid_current", "size": len(fresh_current_bytes), "updated_at": 1},
        "reference/suspensions.parquet": {"fid": "fid_new", "size": len(new_bytes), "updated_at": 1},
        "stock/1m/2025/oversized-example.parquet": {"fid": "fid_hist", "size": 4_000_000_000, "updated_at": 1},
    }

    calls = []

    def fake_download(fid: str, temp_dir: Path, name: str) -> Path:
        calls.append(fid)
        temp_dir.mkdir(parents=True, exist_ok=True)
        out = temp_dir / name
        out.write_bytes(remote_blobs[fid])
        return out

    res = sync_from_manifest(local_root, manifest, remote_index, fake_download, retry_delay_s=0)

    assert res["skipped_up_to_date"] == ["stock/1m/2026/2026-10.part-00.parquet"]
    assert set(res["downloaded"]) == {
        "stock/1m/2026/2026-12.part-02.parquet",
        "reference/suspensions.parquet",
    }
    assert res["skipped_over_50mb"] == ["stock/1m/2025/oversized-example.parquet"]
    assert res["failed_checksum"] == []
    assert stale_path.read_bytes() == fresh_current_bytes
    assert (local_root / "reference/suspensions.parquet").read_bytes() == new_bytes
    assert extra_local.exists() and extra_local.read_text(encoding="utf-8") == "keep me"


def test_sync_retries_on_sha256_mismatch_and_succeeds(tmp_path: Path) -> None:
    good_bytes = b"good-payload"
    manifest = {
        "version": "v_retry",
        "files": [{"path": "stock/1d/2026.parquet", "size": len(good_bytes), "sha256": _sha(good_bytes)}],
    }
    remote_index = {"stock/1d/2026.parquet": {"fid": "fid_1d", "size": len(good_bytes), "updated_at": 1}}

    attempts = {"n": 0}

    def flaky_download(fid: str, temp_dir: Path, name: str) -> Path:
        attempts["n"] += 1
        temp_dir.mkdir(parents=True, exist_ok=True)
        out = temp_dir / name
        # First attempt simulates mid-update corrupt/stale bytes; second attempt returns good bytes
        out.write_bytes(b"corrupt-mid-update" if attempts["n"] == 1 else good_bytes)
        return out

    res = sync_from_manifest(tmp_path, manifest, remote_index, flaky_download, max_retries=2, retry_delay_s=0)
    assert attempts["n"] == 2
    assert res["downloaded"] == ["stock/1d/2026.parquet"]
    assert res["failed_checksum"] == []
    assert (tmp_path / "stock/1d/2026.parquet").read_bytes() == good_bytes


def test_prefix_limits_sync_to_selected_paths(tmp_path: Path) -> None:
    a, b = b"daily-2024", b"minute-2024-03"
    manifest = {"files": [
        {"path": "stock/1d/2024.parquet", "size": len(a), "sha256": _sha(a)},
        {"path": "stock/1m/2024/2024-03.part-00.parquet", "size": len(b), "sha256": _sha(b)},
    ]}
    remote_index = {
        "stock/1d/2024.parquet": {"fid": "a", "size": len(a), "updated_at": 1},
        "stock/1m/2024/2024-03.part-00.parquet": {"fid": "b", "size": len(b), "updated_at": 1},
    }
    blobs = {"a": a, "b": b}

    def dl(fid: str, temp_dir: Path, name: str) -> Path:
        temp_dir.mkdir(parents=True, exist_ok=True)
        out = temp_dir / name
        out.write_bytes(blobs[fid])
        return out

    res = sync_from_manifest(tmp_path, manifest, remote_index, dl, retry_delay_s=0, prefixes=["stock/1d/"])
    assert res["downloaded"] == ["stock/1d/2024.parquet"]
    assert res["not_selected"] == 1
    assert not (tmp_path / "stock/1m").exists()


def test_share_url_passcode_and_prefix_pruning() -> None:
    from sync_datahub import QuarkShareClient, dir_may_contain, split_share_url

    assert split_share_url("https://pan.quark.cn/s/abc?pwd=b9dp") == ("https://pan.quark.cn/s/abc", "b9dp")
    c = QuarkShareClient("cli.cjs", "https://pan.quark.cn/s/abc?pwd=b9dp")
    assert c.share_url == "https://pan.quark.cn/s/abc" and c.passcode == "b9dp"
    assert c._share_args() == ["share-detail", "--url", "https://pan.quark.cn/s/abc?pwd=b9dp", "--passcode", "b9dp"]
    assert QuarkShareClient("cli.cjs", "https://pan.quark.cn/s/abc?pwd=x", passcode="y").passcode == "y"

    pre = ("stock/1d/", "reference/trade_calendar.parquet")
    assert dir_may_contain("stock", pre) and dir_may_contain("stock/1d", pre)
    assert dir_may_contain("reference", pre)
    assert not dir_may_contain("stock/1m", pre) and not dir_may_contain("index", pre)
    assert dir_may_contain("anything", ())


def test_list_dir_reads_every_page() -> None:
    from sync_datahub import PAGE_SIZE, QuarkShareClient

    everything = [{"fid": str(i), "filename": f"{i}.parquet"} for i in range(PAGE_SIZE * 2 + 3)]
    c = QuarkShareClient("cli.cjs", "https://pan.quark.cn/s/abc?pwd=b9dp")

    def fake_run(args: list[str]) -> dict:
        page = int(args[args.index("--page") + 1])
        return {"code": 0, "data": {"files": everything[(page - 1) * PAGE_SIZE: page * PAGE_SIZE]}}

    c._run = fake_run
    assert len(c._list_dir("root")) == len(everything)
