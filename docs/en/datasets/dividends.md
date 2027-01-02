<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/dividends.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/dividends.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](../index.html) / [Datasets](index.html) / Dividends and share distributions

fundamental/dividends/<YYYY>.parquet

# Dividends and share distributions

Dividends and share distributions covers 1991-02-26 to 2027-01-01: 37 files, 272,207 rows, 2.2 MB. Updated every trading day; free download, no registration.

`fundamental/dividends/` holds 272,207 rows, one per stage (proposal, approval, implementation), with cash per share, share ratios, record, ex and pay dates.

- **Files**: 37
- **Rows**: 272,207
- **Size**: 2.2 MB
- **Date range**: 1991-02-26 .. 2027-01-01
- **Updates**: Updated every trading day
- **File status**: 36 archived / 1 updating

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
| `progress` | `string` | — | Stage, in Chinese |
| `cash_dividend_pre_tax / _after_tax` | `double` | CNY/share | Cash per share before / after tax |
| `share_dividend_per_share` | `double` | shares | Bonus and conversion shares per share |
| `record_date / ex_date / pay_date` | `date32` | date | Record / ex / pay date |

## Read example

```python
import polars as pl

d = pl.read_parquet("fundamental/dividends/*.parquet")
paid = d.filter((pl.col("progress") == "实施") & (pl.col("symbol") == "600519.XSHG"))
print(paid.select("report_period", "ex_date", "cash_dividend_pre_tax").tail(3))
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 1991 | 1 | 4 | 6.4 KB | 1991-02-26 .. 1991-06-30 |
| 1992 | 1 | 26 | 6.8 KB | 1992-03-14 .. 1992-12-10 |
| 1993 | 1 | 69 | 8.3 KB | 1992-12-31 .. 1993-12-30 |
| 1994 | 1 | 224 | 10.7 KB | 1993-12-31 .. 1994-12-29 |
| 1995 | 1 | 324 | 12.5 KB | 1994-12-31 .. 1995-12-22 |
| 1996 | 1 | 441 | 13.8 KB | 1996-02-09 .. 1996-12-28 |
| 1997 | 1 | 918 | 19.5 KB | 1997-01-02 .. 1997-12-30 |
| 1998 | 1 | 1,557 | 23.5 KB | 1997-12-31 .. 1998-12-28 |
| 1999 | 1 | 1,803 | 24.5 KB | 1998-12-31 .. 1999-12-29 |
| 2000 | 1 | 2,009 | 25.6 KB | 2000-01-27 .. 2000-12-14 |
| 2001 | 1 | 2,298 | 30.2 KB | 2001-01-17 .. 2001-12-22 |
| 2002 | 1 | 2,417 | 29.2 KB | 2002-01-28 .. 2002-12-28 |
| 2003 | 1 | 2,565 | 29.8 KB | 2003-02-11 .. 2003-12-22 |
| 2004 | 1 | 2,731 | 30.9 KB | 2004-01-07 .. 2004-12-25 |
| 2005 | 1 | 2,861 | 32.3 KB | 2005-01-29 .. 2005-12-28 |
| 2006 | 1 | 3,098 | 38.0 KB | 2006-01-04 .. 2006-12-28 |
| 2007 | 1 | 3,145 | 36.3 KB | 2006-12-29 .. 2007-12-25 |
| 2008 | 1 | 3,358 | 38.4 KB | 2008-01-10 .. 2008-12-25 |
| 2009 | 1 | 3,413 | 36.6 KB | 2009-02-05 .. 2009-12-09 |
| 2010 | 1 | 3,886 | 40.9 KB | 2010-01-09 .. 2010-12-24 |
| 2011 | 1 | 4,583 | 48.0 KB | 2011-01-18 .. 2011-12-28 |
| 2012 | 1 | 5,041 | 52.0 KB | 2012-02-09 .. 2012-12-26 |
| 2013 | 1 | 5,195 | 53.7 KB | 2013-01-04 .. 2013-12-26 |
| 2014 | 1 | 5,265 | 57.0 KB | 2014-01-01 .. 2014-12-26 |
| 2015 | 1 | 5,797 | 63.8 KB | 2014-12-31 .. 2015-12-22 |
| 2016 | 1 | 6,071 | 64.1 KB | 2016-01-07 .. 2016-12-27 |
| 2017 | 1 | 6,796 | 69.3 KB | 2017-01-11 .. 2017-12-26 |
| 2018 | 1 | 10,772 | 88.2 KB | 2018-01-04 .. 2018-12-27 |
| 2019 | 1 | 17,520 | 104.1 KB | 2018-12-29 .. 2019-12-25 |
| 2020 | 1 | 18,671 | 108.6 KB | 2020-01-03 .. 2020-12-29 |
| 2021 | 1 | 21,144 | 129.9 KB | 2021-01-01 .. 2021-12-30 |
| 2022 | 1 | 23,037 | 139.0 KB | 2021-12-31 .. 2022-12-22 |
| 2023 | 1 | 24,663 | 148.2 KB | 2023-01-05 .. 2023-12-27 |
| 2024 | 1 | 26,501 | 179.7 KB | 2023-12-29 .. 2024-12-30 |
| 2025 | 1 | 26,695 | 191.8 KB | 2024-12-31 .. 2025-12-30 |
| 2026 | 1 | 27,296 | 197.4 KB | 2025-12-31 .. 2026-12-30 |
| 2027 | 1 | 13 | 6.5 KB | 2026-12-31 .. 2027-01-01 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
