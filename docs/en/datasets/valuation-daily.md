<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/valuation-daily.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/valuation-daily.md
> Data through: 2026-12-25 · Page generated: 2026-12-27 · Data version: v2.20261227.133734

[Home](../index.html) / [Datasets](index.html) / Daily PE / PB / PS (2011–2026)

fundamental/valuation_daily/<YYYY>.parquet

# Daily PE / PB / PS (2011–2026)

Daily PE / PB / PS (2011–2026) covers 2011-01-04 to 2026-12-25: 16 files, 14,433,334 rows, 435.1 MB. Updated every trading day; free download, no registration.

`fundamental/valuation_daily/` gives PE (TTM), PB, PS (TTM), dividend yield and market cap per stock and trading day: 14,433,334 rows. A report counts from the next trading day after publication, and the fiscal period used is stated.

- **Files**: 16
- **Rows**: 14,433,334
- **Size**: 435.1 MB
- **Date range**: 2011-01-04 .. 2026-12-25
- **Updates**: Updated every trading day
- **File status**: 15 archived / 1 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `date32` | date | Trading day |
| `close` | `double` | CNY | Raw close |
| `total_mv` | `double` | CNY | Total market value |
| `pe_ttm / pb / ps_ttm` | `double` | x | PE / PB / PS |
| `dividend_yield_ttm` | `double` | % | Trailing dividend yield |
| `income_report_period / balance_report_period` | `date32` | date | Fiscal period of the statements used |

## Read example

```python
import polars as pl

v = pl.read_parquet("fundamental/valuation_daily/2024.parquet")
print(v.filter(pl.col("symbol") == "600519.XSHG").tail(3))
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 517,695 | 15.1 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 571,411 | 16.0 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 569,588 | 16.1 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 575,331 | 16.8 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 578,398 | 19.0 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 655,448 | 19.9 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 757,061 | 22.3 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 827,873 | 24.7 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 897,282 | 26.2 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 966,493 | 28.6 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,086,890 | 32.6 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,180,855 | 36.2 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,273,852 | 37.2 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,313,795 | 40.5 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,333,385 | 41.2 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,327,977 | 42.8 MB | 2026-01-05 .. 2026-12-25 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
