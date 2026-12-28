<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/earnings-express.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/earnings-express.md
> Data through: 2026-12-28 · Page generated: 2026-12-28 · Data version: v2.20261228.180438

[Home](../index.html) / [Datasets](index.html) / Preliminary earnings

fundamental/earnings_express/<YYYY>.parquet

# Preliminary earnings

Preliminary earnings covers 2005-04-19 to 2026-11-06: 22 files, 28,588 rows, 1.4 MB. Updated every trading day; free download, no registration.

`fundamental/earnings_express/` holds 28,588 preliminary earnings reports: revenue, profit, assets and equity published ahead of the full report.

- **Files**: 22
- **Rows**: 28,588
- **Size**: 1.4 MB
- **Date range**: 2005-04-19 .. 2026-11-06
- **Updates**: Updated every trading day
- **File status**: 21 archived / 1 updating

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
| `revenue / operating_profit / total_profit / net_profit_parent` | `double` | CNY | Revenue / operating / total / parent net profit |
| `total_assets / equity_parent` | `double` | CNY | Assets / parent equity |
| `diluted_eps / diluted_roe / bps` | `double` | CNY, % | EPS / ROE / book value per share |

## Read example

```python
import polars as pl

e = pl.read_parquet("fundamental/earnings_express/*.parquet")
print(e.filter(pl.col("symbol") == "600036.XSHG").tail(3))
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2005 | 1 | 43 | 7.8 KB | 2005-04-19 .. 2005-10-19 |
| 2006 | 1 | 171 | 13.6 KB | 2006-01-14 .. 2006-10-24 |
| 2007 | 1 | 268 | 18.1 KB | 2007-01-05 .. 2007-10-26 |
| 2008 | 1 | 499 | 27.7 KB | 2007-12-28 .. 2008-12-30 |
| 2009 | 1 | 549 | 30.8 KB | 2009-01-06 .. 2009-10-21 |
| 2010 | 1 | 726 | 38.0 KB | 2010-01-05 .. 2010-10-28 |
| 2011 | 1 | 1,198 | 58.9 KB | 2011-01-05 .. 2011-10-26 |
| 2012 | 1 | 1,442 | 70.0 KB | 2012-01-05 .. 2012-10-30 |
| 2013 | 1 | 1,594 | 76.4 KB | 2013-01-05 .. 2013-10-26 |
| 2014 | 1 | 1,479 | 72.3 KB | 2014-01-04 .. 2014-10-28 |
| 2015 | 1 | 1,632 | 78.9 KB | 2015-01-06 .. 2015-10-22 |
| 2016 | 1 | 1,740 | 83.3 KB | 2016-01-05 .. 2016-11-16 |
| 2017 | 1 | 1,907 | 91.3 KB | 2017-01-04 .. 2017-11-08 |
| 2018 | 1 | 2,290 | 108.1 KB | 2018-01-04 .. 2018-10-31 |
| 2019 | 1 | 2,210 | 106.2 KB | 2019-01-04 .. 2019-10-22 |
| 2020 | 1 | 2,262 | 108.2 KB | 2020-01-07 .. 2020-10-27 |
| 2021 | 1 | 1,757 | 85.6 KB | 2021-01-07 .. 2021-10-26 |
| 2022 | 1 | 1,553 | 75.2 KB | 2022-01-05 .. 2022-10-26 |
| 2023 | 1 | 1,432 | 67.6 KB | 2023-01-06 .. 2023-11-10 |
| 2024 | 1 | 1,334 | 62.1 KB | 2024-01-05 .. 2024-10-29 |
| 2025 | 1 | 1,259 | 59.5 KB | 2025-01-08 .. 2025-10-22 |
| 2026 | 1 | 1,243 | 57.9 KB | 2026-01-05 .. 2026-11-06 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
