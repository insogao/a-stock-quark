<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/earnings-forecast.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/earnings-forecast.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](../index.html) / [Datasets](index.html) / Earnings pre-announcements

fundamental/earnings_forecast/<YYYY>.parquet

# Earnings pre-announcements

Earnings pre-announcements covers 2002-04-16 to 2026-12-31: 26 files, 125,775 rows, 13.1 MB. Updated every trading day; free download, no registration.

`fundamental/earnings_forecast/` holds 125,775 earnings pre-announcements with type, net profit range, change range, prior-year profit and the company's stated reason; later corrections are kept as numbered versions (most complete from 2013 onward).

- **Files**: 26
- **Rows**: 125,775
- **Size**: 13.1 MB
- **Date range**: 2002-04-16 .. 2026-12-31
- **Updates**: Updated every trading day
- **File status**: 25 archived / 1 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `report_period` | `date32` | date | Fiscal period end |
| `announcement_date` | `date32` | date | Announcement date |
| `available_date` | `date32` | date | First usable day: next trading day after publication |
| `version_seq` | `int32` | — | Version number, 0 = first |
| `is_restatement` | `bool` | — | Whether the row is a revision |
| `first_announcement_date` | `date32` | date | First announcement date |
| `forecast_type` | `string` | — | Type, in Chinese |
| `change_pct_min / change_pct_max` | `double` | % | Profit change range |
| `net_profit_min_cny / net_profit_max_cny` | `double` | CNY | Net profit range |
| `last_year_net_profit_cny` | `double` | CNY | Prior-year profit |
| `summary / change_reason` | `string` | — | Summary / reason, in Chinese |

## Read example

```python
import polars as pl

f = pl.read_parquet("fundamental/earnings_forecast/*.parquet")
print(f.filter(pl.col("symbol") == "300750.XSHE").tail(3))
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2002 | 1 | 737 | 15.8 KB | 2002-04-16 .. 2002-12-30 |
| 2003 | 1 | 1,332 | 26.3 KB | 2002-12-31 .. 2003-12-30 |
| 2004 | 1 | 1,634 | 31.4 KB | 2003-12-31 .. 2004-12-30 |
| 2005 | 1 | 1,681 | 40.2 KB | 2004-12-31 .. 2005-12-29 |
| 2006 | 1 | 1,658 | 41.7 KB | 2005-12-30 .. 2006-12-28 |
| 2007 | 1 | 2,495 | 59.4 KB | 2006-12-29 .. 2007-12-27 |
| 2008 | 1 | 2,744 | 66.8 KB | 2007-12-28 .. 2008-12-30 |
| 2009 | 1 | 2,988 | 82.3 KB | 2008-12-31 .. 2009-12-30 |
| 2010 | 1 | 3,537 | 90.3 KB | 2009-12-31 .. 2010-12-30 |
| 2011 | 1 | 3,948 | 101.6 KB | 2010-12-31 .. 2011-12-29 |
| 2012 | 1 | 5,702 | 181.0 KB | 2011-12-30 .. 2012-12-29 |
| 2013 | 1 | 6,391 | 218.6 KB | 2012-12-31 .. 2013-12-28 |
| 2014 | 1 | 6,784 | 223.2 KB | 2013-12-31 .. 2014-12-30 |
| 2015 | 1 | 7,564 | 255.3 KB | 2014-12-31 .. 2015-12-30 |
| 2016 | 1 | 8,234 | 283.4 KB | 2015-12-31 .. 2016-12-29 |
| 2017 | 1 | 9,308 | 773.9 KB | 2016-12-30 .. 2017-12-28 |
| 2018 | 1 | 9,328 | 1.1 MB | 2017-12-29 .. 2018-12-27 |
| 2019 | 1 | 7,714 | 1.1 MB | 2018-12-28 .. 2019-12-30 |
| 2020 | 1 | 7,955 | 1.3 MB | 2019-12-31 .. 2020-12-30 |
| 2021 | 1 | 7,256 | 1.3 MB | 2020-12-31 .. 2021-12-30 |
| 2022 | 1 | 5,789 | 1.2 MB | 2021-12-31 .. 2022-12-29 |
| 2023 | 1 | 5,410 | 1.1 MB | 2022-12-30 .. 2023-12-28 |
| 2024 | 1 | 5,122 | 1.1 MB | 2023-12-29 .. 2024-12-26 |
| 2025 | 1 | 4,981 | 1.1 MB | 2024-12-31 .. 2025-12-29 |
| 2026 | 1 | 5,482 | 1.2 MB | 2025-12-31 .. 2026-12-30 |
| 2027 | 1 | 1 | 7.1 KB | 2026-12-31 .. 2026-12-31 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
