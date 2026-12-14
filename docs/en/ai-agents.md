<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/ai-agents.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/ai-agents.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../en/index.html) / For AI agents

# Instructions for AI agents

This page is an executable brief: log in with the official drive skill, save the public share, download only the files listed in `manifest.json`, verify each SHA256, then read with pandas or pyarrow. The dataset covers 2011-01-04 to 2026-12-10: 1,275 files, 41.17 GB, every file under 48 MB.

Written for an AI agent, not for a browser visitor. Follow the steps in order; each one can be verified independently before moving on.

## 0. Three hard rules first

The data is Parquet under `<local dir>/stock/…`; every file is under 48 MB, so a full first pull can be automated.

Use the v2 share only. The old v1 tree is frozen at 2026-12-10; never merge the two.

The 1-minute `ts` is the bar **END** time: `09:30` is the call-auction bar and there are 241 bars per day. Never treat it as the start.

## 1. Install the official drive skill and log in

Install the official skill from `https://github.com/quark-clouddrive/quarkclouddrive_offical`.

Call its `login` command and hand the generated link or QR code to the user; the user scans or approves it.

Verify with `get-user-info`, then ask the user for a local root directory (referred to as `./a-stock-data`).

## 2. Save the share and pull the first copy

Save `https://pan.quark.cn/s/751796d2385a` (passcode `b9dp`) to the user's drive, then download it into `<local dir>` keeping relative paths.

Prefer the repository's sync script: it pulls changed files only, replaces atomically, verifies SHA256 and retries on failure.

```bash
python sync_datahub.py \
  --cli "<path/to/quark-drive.cjs>" \
  --share-url "https://pan.quark.cn/s/751796d2385a" \
  --passcode "b9dp" \
  --local-dir "./a-stock-data"
```

## 3. Pick files for the task instead of pulling everything

The full tree is 1,275 files and 41.17 GB; most tasks need a small subset. Read `files[].path` in `manifest.json` first, then decide what to download.

| Task | Files needed | Notes |
| --- | --- | --- |
| Daily bars only | `stock/1d/<YYYY>.parquet` (16 files) + `stock/adj_factor/<YYYY>.parquet` + `reference/trade_calendar.parquet` | Daily bars and factors are one file per year; align on the calendar first. |
| One year of 1-minute bars | `stock/1m/<YYYY>/*.parquet` | 34–125 monthly parts for that year, depending on trading density. |
| All 1-minute bars | `stock/1m/**` (1,157 files, 40.50 GB) | Split by month, so it can be pulled incrementally. |
| Latest increment | the files with `state == "open"` in `manifest.json` (current-month minute parts, current-year daily, factor, price-limit, share-capital and chip tables) | Every `open` file may still be appended or rewritten; `sealed` files do not change. |
| Reference tables | `reference/**` (77 files) | Master, calendar, suspensions, limits, capital, industry, chips, unlocks, trades. |
| Index bars | `index/1d/*.parquet` (9 files) | Index file names use `.SH` / `.SZ` / `.CSI`. |

## 4. Verify every file

Verify immediately after download. `sealed` files never change; `open` files are still being appended and may change within the day. On a mismatch, wait 1–2 minutes, re-fetch `manifest.json` and the file, then retry.

```python
import hashlib, json, pathlib

root = pathlib.Path("./a-stock-data")
man = json.loads((root / "manifest.json").read_text(encoding="utf-8"))

def sha256(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

bad = []
for e in man["files"]:
    p = root / e["path"]
    if not p.exists():
        bad.append((e["path"], "missing"))
    elif p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])
```

## 5. Load it: pandas and pyarrow

1-minute and daily bars share 8 columns (`ts, symbol, open, high, low, close, volume, amount`); `volume` is in shares and `amount` is in CNY.

```python
import pandas as pd

# One year of daily bars
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# One month of minute bars
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# A reference table
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")
```

```python
import pyarrow.dataset as ds

d = ds.dataset("a-stock-data/stock/1m/2024", format="parquet")
t = d.to_table(filter=ds.field("symbol") == "600000.XSHG")
df = t.to_pandas()
```

## 6. Conventions and hard rules

- `ts`: 1-minute bars use the bar **END** time (`09:30` call auction, `09:31` covers 09:30:00–09:30:59, 241 bars per day); daily bars store 00:00 UTC of the day in milliseconds.
- Units: `volume` is in shares (already multiplied from lots by 100) and `amount` is in CNY (already multiplied from thousands), so no conversion is needed.
- Adjustment: factors are a change-event table; align with a backward asof on `(symbol, date)`. Backward-adjusted = raw x factor; forward-adjusted = raw x f(t) / f(anchor date); prices only.
- Sealed holdout: data from `2026-10-01` onward is evaluation-only and must not enter training, tuning or feature selection; slice with `ts < 2026-10-01` when loading.
- `sealed` files never change; only `open` files are appended. On a `sha256` mismatch, retry rather than overwrite or mixing sources.
- Stock symbols use `.XSHG` / `.XSHE` / `.XBSE`; two exceptions: `stock/adj_factor/` uses `.SH` / `.SZ` / `.BJ` / `.NQ` (map `.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE`, drop `.NQ`), and `index/1d` / `index/1m` use `.SH` / `.SZ` / `.CSI`.
- Suspensions: fully suspended stocks are filled with 241 zero-volume flat bars from 2011 to 2026-09; from 2026-10 the fill stops, so read `reference/suspensions.parquet`.

## 7. Level-2 trial package (optional)

If the task needs book depth or tick detail, fetch the trial package `https://pan.quark.cn/s/fb9b51845360` (passcode `dZqV`): 2026-09 to 2026-11, 59 trading days. The CSV package includes ETFs and convertible bonds, and a stocks-only Parquet set covers 2026-11. Prices are x10000 and volume is in shares, unlike v2's CNY/share units.

## 8. Definition of done

- Every downloaded file passes the `size` and `sha256` check against `manifest.json`, or is explicitly reported as missing.
- Report back to the user: local path, file count, date range covered, and any failed files.
- Never copy `manifest.json` or parquet files into a code repository.

## Related pages

- [1-minute bars](../en/datasets/stock-1m.html)
- [Datasets](../en/datasets/index.html)
- [Data quality](../en/quality.html)
- [L2 trial](../en/l2-trial.html)
- [llms.txt](../llms.txt)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
