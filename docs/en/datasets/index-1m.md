<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/index-1m.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/index-1m.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Broad-market index 1-minute bars (6 indices)

index/1m/<code>/<YYYY>.parquet

# Broad-market index 1-minute bars (6 indices)

Broad-market index 1-minute bars (6 indices) at `index/1m/<code>/<YYYY>.parquet` covers 2011-01-04 to 2026-11-30: 82 files, 4,766,016 rows, 210.7 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`index/1m/` holds 1-minute bars for 6 broad indices: SSE Composite, CSI 300, STAR 50, CSI 1000, SZSE Component and ChiNext. Each index is one directory with one Parquet file per year (`index/1m/<code>/<YYYY>.parquet`), 82 files in total. The columns match the stock 1-minute bars exactly; `symbol` uses `.SH` / `.SZ` instead of `.XSHG` / `.XSHE`, so index and stock minute bars can share one loader.

- **Files**: **82**
- **Rows**: **4,766,016**
- **Size**: **210.7 MB**
- **Date range**: **2011-01-04 .. 2026-11-30**
- **File state**: **76 sealed / 6 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `ts` | `int64` | milliseconds | Bar END time in Unix milliseconds |
| `symbol` | `string` | — | Index code + `.SH` / `.SZ` |
| `open` | `double` | index points | Opening level |
| `high` | `double` | index points | High level |
| `low` | `double` | index points | Low level |
| `close` | `double` | index points | Closing level |
| `volume` | `double` | shares | Volume in shares; unavailable for `000688.SH` |
| `amount` | `double` | CNY | Turnover in CNY; unavailable for `000688.SH` |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 4 | 235,216 | 9.5 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 4 | 234,252 | 9.4 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 4 | 229,432 | 9.3 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 4 | 236,180 | 9.5 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 5 | 294,020 | 13.7 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 5 | 294,020 | 12.9 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 5 | 294,020 | 12.2 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 5 | 292,815 | 12.7 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 5 | 294,020 | 12.6 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 5 | 292,815 | 12.9 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 6 | 351,378 | 15.0 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 6 | 349,932 | 15.1 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 6 | 349,932 | 16.0 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 6 | 349,932 | 17.0 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 6 | 351,378 | 17.0 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 6 | 316,674 | 15.8 MB | 2026-01-05 .. 2026-11-30 |

## Known caveats

- `ts` is the bar END time too: `09:30` is the call-auction bar, `09:31` covers 09:30:00-09:30:59, and there are 241 bars per day (no `13:00` bar).
- `open/high/low/close` are index levels, not CNY prices; do not treat them as tradable prices.
- For `000688.SH` (STAR 50) `volume` / `amount` are on a different, non-constant scale from the daily bars: use `index/1d` for turnover, the OHLC is exact.
- Only 6 of the 9 indices in `index/1d` have minute bars; CSI 500, CNI 2000 and CSI 2000 do not.
- `000688.SH` starts 2021-01-04 and `000852.SH` starts 2015-01-05, so they cannot backfill earlier daily history.

## Read example

```python
import polars as pl

bars = pl.read_parquet("index/1m/000300.SH/2024.parquet")
hs300 = (bars.with_columns(
            pl.from_epoch("ts", time_unit="ms").dt.convert_time_zone("Asia/Shanghai").alias("dt"))
         .select(["dt", "open", "high", "low", "close", "volume"]))
print(hs300.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
