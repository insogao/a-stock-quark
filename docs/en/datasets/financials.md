<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/financials.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/financials.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](../index.html) / [Datasets](index.html) / Financial statements and ratios (point-in-time)

fundamental/financials_pit/<YYYY>.parquet

# Financial statements and ratios (point-in-time)

Financial statements and ratios (point-in-time) covers 1995-07-05 to 2026-12-16: 33 files, 354,825 rows, 76.5 MB. Updated every trading day; free download, no registration.

`fundamental/financials_pit/` holds core statement items, common ratios, YoY growth, single-quarter and trailing-twelve-month values: 354,825 rows. Every row carries its announcement date and first usable day, and each revision is kept as its own row.

- **Files**: 33
- **Rows**: 354,825
- **Size**: 76.5 MB
- **Date range**: 1995-07-05 .. 2026-12-16
- **Updates**: Updated every trading day
- **File status**: 32 archived / 1 updating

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
| `revision_date` | `date32` | date | Publication date of this version |
| `total_revenue / revenue` | `double` | CNY | Total / operating revenue |
| `net_profit_parent` | `double` | CNY | Net profit to parent (`_q` quarter, `_ttm` trailing year) |
| `net_profit_parent_deducted` | `double` | CNY | Net profit excluding non-recurring items |
| `total_assets / total_liabilities / equity_parent` | `double` | CNY | Assets / liabilities / parent equity |
| `cashflow_operating / _investing / _financing` | `double` | CNY | Operating / investing / financing cash flow |
| `roe / roe_deducted / roa / roic` | `double` | % | Return ratios |
| `gross_margin / net_margin / debt_to_assets` | `double` | % | Margins and leverage |
| `revenue_yoy / net_profit_parent_yoy` | `double` | % | Year-on-year growth |
| `is_financial` | `bool` | — | Bank, insurer or broker |
| `original_overwritten` | `bool` | — | First-published figures replaced |

## Read example

```python
import polars as pl
from datetime import date

t = date(2024, 5, 6)
fin = (pl.scan_parquet("fundamental/financials_pit/*.parquet")
         .filter(pl.col("available_date") <= t)
         .sort("symbol", "report_period", "version_seq")
         .group_by("symbol", maintain_order=True).last()
         .collect())
print(fin.select("symbol", "report_period", "available_date", "roe").head())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 1995 | 1 | 260 | 51.1 KB | 1995-07-05 .. 1995-11-25 |
| 1996 | 1 | 896 | 156.3 KB | 1996-01-04 .. 1996-12-24 |
| 1997 | 1 | 1,538 | 246.4 KB | 1997-01-04 .. 1997-12-17 |
| 1998 | 1 | 1,704 | 305.5 KB | 1998-01-05 .. 1998-12-23 |
| 1999 | 1 | 1,858 | 327.1 KB | 1999-01-06 .. 1999-12-18 |
| 2000 | 1 | 2,325 | 398.0 KB | 2000-01-08 .. 2000-12-22 |
| 2001 | 1 | 2,430 | 442.8 KB | 2000-12-30 .. 2001-12-20 |
| 2002 | 1 | 4,712 | 814.3 KB | 2002-01-05 .. 2002-12-24 |
| 2003 | 1 | 4,829 | 893.6 KB | 2002-10-12 .. 2003-12-29 |
| 2004 | 1 | 5,424 | 1.0 MB | 2003-03-21 .. 2004-12-22 |
| 2005 | 1 | 5,162 | 984.8 KB | 2003-01-29 .. 2005-12-09 |
| 2006 | 1 | 1,756 | 393.9 KB | 1999-04-22 .. 2006-12-28 |
| 2007 | 1 | 9,335 | 1.9 MB | 2001-02-22 .. 2007-12-27 |
| 2008 | 1 | 8,372 | 1.8 MB | 2002-04-16 .. 2008-12-22 |
| 2009 | 1 | 7,356 | 1.6 MB | 2003-04-15 .. 2009-12-29 |
| 2010 | 1 | 10,051 | 2.1 MB | 2008-02-23 .. 2010-12-30 |
| 2011 | 1 | 11,082 | 2.3 MB | 2005-03-26 .. 2011-12-29 |
| 2012 | 1 | 11,300 | 2.4 MB | 2008-04-12 .. 2012-12-27 |
| 2013 | 1 | 10,339 | 2.3 MB | 2003-03-07 .. 2013-12-25 |
| 2014 | 1 | 12,594 | 2.7 MB | 2010-04-23 .. 2014-12-30 |
| 2015 | 1 | 14,209 | 3.0 MB | 2010-02-27 .. 2015-12-29 |
| 2016 | 1 | 16,032 | 3.3 MB | 2011-04-27 .. 2016-12-29 |
| 2017 | 1 | 17,960 | 3.7 MB | 2010-04-28 .. 2017-12-27 |
| 2018 | 1 | 17,061 | 3.7 MB | 2014-01-08 .. 2018-12-27 |
| 2019 | 1 | 17,029 | 3.8 MB | 2008-02-22 .. 2019-12-30 |
| 2020 | 1 | 19,625 | 4.3 MB | 2010-04-10 .. 2020-12-30 |
| 2021 | 1 | 22,398 | 4.9 MB | 2009-03-30 .. 2021-12-30 |
| 2022 | 1 | 23,355 | 5.2 MB | 2010-04-13 .. 2022-12-29 |
| 2023 | 1 | 23,071 | 5.2 MB | 2018-04-13 .. 2023-12-28 |
| 2024 | 1 | 22,702 | 5.2 MB | 2018-04-26 .. 2024-12-30 |
| 2025 | 1 | 23,492 | 5.3 MB | 2018-08-30 .. 2025-12-30 |
| 2026 | 1 | 24,565 | 5.5 MB | 2015-03-31 .. 2026-12-16 |
| 2027 | 1 | 3 | 19.2 KB | 2026-04-17 .. 2026-04-30 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
