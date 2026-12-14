<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/price-limits.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/price-limits.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Daily price limits (2011–2026)

reference/price_limits/<YYYY>.parquet

# Daily price limits (2011–2026)

Daily price limits (2011–2026) at `reference/price_limits/<YYYY>.parquet` covers 2011-01-04 to 2026-12-10: 16 files, 14,371,980 rows, 128.3 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/price_limits/` stores daily price limits by year: 16 files for 2011–2026, one row per daily bar (its row count matches `stock/1d` row for row). Each row provides the reference previous close, the limit rate, and upper and lower limits, while retaining rule-computed values and `limit_basis` (`official` / `computed` / `none`) so official and derived prices stay distinguishable.

- **Files**: **16**
- **Rows**: **14,371,980**
- **Size**: **128.3 MB**
- **Date range**: **2011-01-04 .. 2026-12-10**
- **File state**: **15 sealed / 1 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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
| 2026 | 1 | 1,266,623 | 12.0 MB | 2026-01-05 .. 2026-12-10 |

## Known caveats

- `limit_basis` separates `official` exchange values, `computed` rule values and `none` (no limit that day); never infer limits from prices.
- Days the exchange marks as unlimited carry no price band instead of a placeholder.
- `limit_rate` is a fraction (0.1 means 10%), not a percentage.
- `is_st_used` records whether ST rules applied; `limit_up_computed` / `limit_down_computed` keep the rule values for comparison with official ones.
- For BSE names, `is_pre_bse_listing` marks rows from the former select-tier phase.

## Read example

```python
import polars as pl

lim = pl.scan_parquet("reference/price_limits/*.parquet")
one = (lim.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 1, 1)))
          .collect())
print(one.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
