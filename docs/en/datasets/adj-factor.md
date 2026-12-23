<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](../index.html) / [Datasets](index.html) / Adjustment factors (ex-date events)

stock/adj_factor/<YYYY>.parquet

# Adjustment factors (ex-date events)

Adjustment factors (ex-date events) covers 1900-01-01 to 2026-12-22: 16 files, 58,519 rows, 745.6 KB. Updated every trading day (new rows on ex-dates); free download, no registration.

Adjustment factors are recorded per ex-rights / ex-dividend event: when a stock goes ex, one row with its cumulative factor is added. One file per year, under 1 MB in total. Read every year and match each bar to the latest factor at or before its date (a backward asof join) to get the factor for any day: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar counterpart, dropped when mapping), mapped `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE` to the bar suffixes; the example below includes the mapping.

- **Files**: 16
- **Rows**: 58,519
- **Size**: 745.6 KB
- **Date range**: 1900-01-01 .. 2026-12-22
- **Updates**: Updated every trading day (new rows on ex-dates)
- **File status**: 15 archived / 1 updating

The 1900-01-01 start comes from opening rows: the 2011 file carries each stock's last pre-2011 factor (mostly 1.0), so a factor is available from the first day of 2011.

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + `.SH` / `.SZ` / `.BJ` (= `.XSHG` / `.XSHE` / `.XBSE` in the bars) |
| `date` | `date32` | date | Ex-date (factor effective date) |
| `adj_factor` | `double` | ratio | Cumulative factor, 1.0 on listing day |

## Read example

```python
import polars as pl

# daily bars for one year
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# factors: read ALL years and map .SH/.SZ/.BJ -> .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\.SH$", ".XSHG")
                         .str.replace(r"\.SZ$", ".XSHE")
                         .str.replace(r"\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG")
        .select(["symbol", "date", "close", "adj_factor", "close_hfq"]).tail())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 7,824 | 63.2 KB | 1900-01-01 .. 2011-12-29 |
| 2012 | 1 | 1,977 | 26.6 KB | 2012-01-05 .. 2012-12-31 |
| 2013 | 1 | 1,958 | 27.4 KB | 2013-01-04 .. 2013-12-24 |
| 2014 | 1 | 2,186 | 30.0 KB | 2014-01-06 .. 2014-12-31 |
| 2015 | 1 | 2,508 | 33.3 KB | 2015-01-06 .. 2015-12-31 |
| 2016 | 1 | 2,481 | 33.3 KB | 2016-01-06 .. 2016-12-30 |
| 2017 | 1 | 3,091 | 39.7 KB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 3,146 | 43.1 KB | 2018-01-03 .. 2018-12-28 |
| 2019 | 1 | 3,060 | 41.5 KB | 2019-01-03 .. 2019-12-31 |
| 2020 | 1 | 3,393 | 44.5 KB | 2020-01-03 .. 2020-12-31 |
| 2021 | 1 | 3,837 | 49.7 KB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 3,974 | 53.0 KB | 2022-01-05 .. 2022-12-30 |
| 2023 | 1 | 4,036 | 54.7 KB | 2023-01-06 .. 2023-12-29 |
| 2024 | 1 | 4,925 | 67.5 KB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 5,074 | 68.9 KB | 2025-01-03 .. 2025-12-31 |
| 2026 | 1 | 5,049 | 69.0 KB | 2026-01-05 .. 2026-12-22 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
