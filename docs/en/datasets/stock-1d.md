<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/stock-1d.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/stock-1d.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / A-share daily bars (2011–2026)

stock/1d/<YYYY>.parquet

# A-share daily bars (2011–2026)

A-share daily bars (2011–2026) at `stock/1d/<YYYY>.parquet` covers 2011-01-04 to 2026-12-14: 16 files, 14,383,131 rows, 253.6 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated daily.

`stock/1d/` stores full-market daily bars by year: 16 files and 14,371,980 rows from 2011-01-04 to 2026-12-10. Daily and 1-minute bars share the same 8-column Arrow schema, so Polars or DuckDB can scan `**/*.parquet` in one pass with no format stitching.

- **Files**: **16**
- **Rows**: **14,383,131**
- **Size**: **253.6 MB**
- **Date range**: **2011-01-04 .. 2026-12-14**
- **File state**: **15 sealed / 1 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `ts` | `int64` | milliseconds | 00:00 UTC of the trading date, in Unix milliseconds |
| `symbol` | `string` | — | 6-digit code + `.XSHG` / `.XSHE` / `.XBSE` |
| `open` | `double` | CNY | Raw, unadjusted price |
| `high` | `double` | CNY | Raw, unadjusted price |
| `low` | `double` | CNY | Raw, unadjusted price |
| `close` | `double` | CNY | Raw, unadjusted price |
| `volume` | `double` | shares | Converted from lots (x100) |
| `amount` | `double` | CNY | Converted from thousand yuan (x1000) |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 517,695 | 8.3 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 571,411 | 9.0 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 569,588 | 9.3 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 575,331 | 9.6 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 578,398 | 11.0 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 655,448 | 12.0 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 757,061 | 13.2 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 827,873 | 14.2 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 897,282 | 15.9 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 966,493 | 17.5 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,086,890 | 19.8 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,180,855 | 21.1 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,273,852 | 22.4 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,313,795 | 23.1 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,333,385 | 24.1 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,277,774 | 23.0 MB | 2026-01-05 .. 2026-12-14 |

## Known caveats

- Daily `ts` is 00:00 UTC of that date in milliseconds; convert with `pl.from_epoch("ts", time_unit="ms").dt.date()`.
- As with 1-minute bars, prices are raw and unadjusted; apply the cumulative factors from `stock/adj_factor/`.
- `volume` is in shares and `amount` in CNY, already converted from source units.
- Do not infer price limits from daily prices; use `reference/price_limits/` and its `limit_basis` column.

## Read example

```python
import polars as pl

px = pl.read_parquet("stock/1d/2024.parquet")
one = (px.filter(pl.col("symbol") == "000001.XSHE")
         .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
         .select(["date", "open", "high", "low", "close", "volume"]))
print(one.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
