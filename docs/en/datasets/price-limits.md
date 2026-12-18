<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/price-limits.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/price-limits.md
> Data through: 2026-12-18 · Page generated: 2026-12-18 · Data version: v2.20261218.170715

[Home](../index.html) / [Datasets](index.html) / Daily price limits (2011–2026)

reference/price_limits/<YYYY>.parquet

# Daily price limits (2011–2026)

Daily price limits (2011–2026) covers 2011-01-04 to 2026-12-18: 16 files, 14,405,427 rows, 128.6 MB. Updated in batches; free download, no registration.

`reference/price_limits/` stores daily price limits by year, matching `stock/1d` row for row over the trading days it covers. Each row gives the reference previous close, the limit rate, the upper and lower limits and flags for touching or closing at a limit; `limit_basis` (`official` / `computed` / `none`) separates exchange-published and rule-computed prices.

- **Files**: 16
- **Rows**: 14,405,427
- **Size**: 128.6 MB
- **Date range**: 2011-01-04 .. 2026-12-18
- **Updates**: Updated in batches
- **File status**: 15 archived / 1 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `date32` | date | Trading date |
| `ref_prev_close` | `double` | CNY | Reference previous close |
| `limit_rate` | `double` | fraction | 0.1 means 10% |
| `limit_up` | `double` | CNY | Limit-up price |
| `limit_down` | `double` | CNY | Limit-down price |
| `limit_up_computed` | `double` | CNY | Rule-computed limit-up |
| `limit_down_computed` | `double` | CNY | Rule-computed limit-down |
| `rule_id` | `string` | — | Applicable rule id |
| `is_st_used` | `bool` | — | Whether ST rules applied |
| `hit_up` | `bool` | — | Touched limit-up |
| `hit_down` | `bool` | — | Touched limit-down |
| `close_at_up` | `bool` | — | Closed at limit-up |
| `close_at_down` | `bool` | — | Closed at limit-down |
| `ref_prev_close_method` | `string` | — | Reference-close method |
| `is_pre_bse_listing` | `bool` | — | Pre-BSE-listing phase |
| `limit_uncertain` | `bool` | — | Limit basis uncertain |
| `limit_basis` | `string` | — | `official` / `computed` / `none` |

## Read example

```python
import polars as pl

lim = pl.scan_parquet("reference/price_limits/*.parquet")
one = (lim.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 1, 1)))
          .collect())
print(one.head())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 517,695 | 4.5 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 571,411 | 4.7 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 569,588 | 4.7 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 575,331 | 4.9 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 578,398 | 5.2 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 655,448 | 5.7 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 757,061 | 6.6 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 827,873 | 7.1 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 897,282 | 7.7 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 966,493 | 8.7 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,086,890 | 10.1 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,180,855 | 10.9 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,273,852 | 11.6 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,313,795 | 11.6 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,333,385 | 12.2 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,300,070 | 12.3 MB | 2026-01-05 .. 2026-12-18 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
