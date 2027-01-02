<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/ai-agents.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/ai-agents.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](index.html) / For AI agents

# Instructions for AI agents

An executable brief: set up and log in with the drive skill, choose the download scope for the task, download with the repository's sync script and verify every SHA256, then read with pandas or pyarrow. The data covers 2011-01-04 to 2026-12-31: 1,734 files, 44.77 GB, every file under 48 MB.

Written for AI agents. Follow the steps in order; each can be verified before moving on.

## 0. Three conventions first

The 1-minute `ts` is the bar **END** time: `09:30` is the opening call-auction bar, 241 bars per day.

Bars and reference tables use `.XSHG` / `.XSHE` / `.XBSE`; adjustment factors use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ`), so map them before joining; index file names use `.SH` / `.SZ` / `.CSI`.

Choose the scope for the task first (step 2): the full dataset is 44.77 GB and most tasks need only part of it.

## 1. Set up

Clone this repository to get the sync script `sync_datahub.py`, and confirm Python 3.9+ and Node.js are available:

Install the official Quark Drive skill from [https://github.com/quark-clouddrive/quarkclouddrive_offical](https://github.com/quark-clouddrive/quarkclouddrive_offical) and note the path of its command-line entry `quark-drive.cjs` (search the skill's install directory for that file name if unsure).

Call the skill's `login`, hand the generated link or QR code to the user to scan, then confirm with `get-user-info`. Ask the user for a local directory (referred to as `./a-stock-data`).

```bash
git clone https://github.com/insogao/a-stock-quark.git
cd a-stock-quark
python --version   # 3.9+
node --version     # the drive skill's CLI runs on Node.js
```

## 2. Choose what to download

Pick path prefixes for the task from the table; each one becomes a `--prefix` argument of the sync script. For an exact list, read `files[].path` in `manifest.json` at the share root first.

| Task | `--prefix` | Size |
| --- | --- | --- |
| Daily bars + adjustment | `stock/1d/`, `stock/adj_factor/`, `reference/trade_calendar.parquet` | 33 files, 255.7 MB |
| One year of 1-minute bars | `stock/1m/2024/` (use the target year) | about 1.33 GB–4.12 GB per year |
| All 1-minute bars | `stock/1m/` | 1,164 files, 40.74 GB |
| All fundamentals | `fundamental/` | 134 files, 529.0 MB |
| Statements + daily valuation | `fundamental/financials_pit/`, `fundamental/valuation_daily/` | 49 files, 512.3 MB |
| Earnings guidance + flash reports | `fundamental/earnings_forecast/`, `fundamental/earnings_express/` | 48 files, 14.5 MB |
| Dividends | `fundamental/dividends/` | 37 files, 2.2 MB |
| Reference tables | `reference/` | 77 files, 412.6 MB |
| Broad indices | `index/1d/`, `index/1m/` | 91 files, 212.9 MB |
| Everything | no `--prefix` | 1,734 files, 44.77 GB |

## 3. Download

Run the sync script. Pass the share link with its passcode as `--share-url` (the script parses `?pwd=` itself). It downloads only new or changed files, writes to a temp file, replaces atomically after the SHA256 matches and retries on failure. Re-run the same command for daily updates.

```
# chosen scope: daily bars + adjustment factors + trading calendar
python sync_datahub.py \
  --cli "<path/to/quark-drive.cjs>" \
  --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" \
  --local-dir "./a-stock-data" \
  --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet

# fundamentals only: replace the last line with
#   --prefix fundamental/
# statements + daily valuation only:
#   --prefix fundamental/financials_pit/ --prefix fundamental/valuation_daily/

# everything: run the same command without any --prefix
```

## 4. Verify every file

Check size and SHA256 against `manifest.json` again after downloading. Files with `state` `sealed` are archived and fixed; `open` files are still being appended in the current period. On a mismatch, wait 1–2 minutes, re-fetch `manifest.json` and the file, then retry.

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
        continue  # not in the chosen scope
    if p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])
```

## 5. Load it: pandas and pyarrow

1-minute and daily bars share 8 columns (`ts, symbol, open, high, low, close, volume, amount`); `volume` is in shares and `amount` in CNY.

```python
import pandas as pd

# One year of daily bars
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# One month of minute bars (each month is split into a few part files by size)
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

## 6. Conventions at a glance

- `ts`: 1-minute bars use the bar **END** time (`09:30` call auction, `09:31` covers 09:30:00–09:30:59, 241 bars per day); daily bars store 00:00 UTC of the day in milliseconds.
- Units: `volume` in shares, `amount` in CNY, already converted.
- Adjustment: read every `stock/adj_factor/*.parquet`, map `.SH/.SZ/.BJ` to `.XSHG/.XSHE/.XBSE` (leave out `.NQ` rows), backward-asof join on `(symbol, date)`; backward-adjusted = raw x factor, forward-adjusted = raw x f(t) / f(anchor date), prices only; stocks with no factor use 1.0.
- Indices: `index/1d` and `index/1m` file names and codes use `.SH` / `.SZ` / `.CSI`.
- Suspensions: up to 2026-09, a full-day suspension is 241 zero-volume flat bars; from 2026-10 they are listed in `reference/suspensions.parquet`.
- File status: `sealed` is archived and fixed; `open` is still being appended.

## 7. Level-2 depth and ticks (optional)

If the task needs book depth or tick detail, fetch the [Level-2 share](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV) (the link carries passcode `dZqV`): 59 trading days from September to November 2026; the CSV set covers stocks, ETFs and convertible bonds and November also has a stocks Parquet set. Prices are x10000 integers and volume is in shares.

## 8. Definition of done

- Every file in the chosen scope passes the `size` and `sha256` check.
- Report back: local path, file count, date range covered, and any failed files.
- Never copy `manifest.json` or parquet files into a code repository.

## Related pages

- [A-share 1-minute bars](datasets/stock-1m.html)
- [Datasets](datasets/index.html)
- [Data quality](quality.html)
- [Level-2](level2.html)
- [llms.txt](../llms.txt)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
