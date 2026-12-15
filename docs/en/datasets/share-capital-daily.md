<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/share-capital-daily.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/share-capital-daily.md
> Data through: 2026-12-14 · Page generated: 2026-12-15 · Data version: v2.20261215.170508

[Home](../index.html) / [Datasets](index.html) / Daily share capital and market value

reference/share_capital_daily/<YYYY>.parquet

# Daily share capital and market value

Daily share capital and market value covers 2011-01-04 to 2026-12-10: 16 files, 14,173,764 rows, 179.9 MB. Updated in batches; free download, no registration.

`reference/share_capital_daily/` gives share capital and market value for every stock-day by year: total, float and free-float shares, total and float market cap, and free-float turnover, everything needed for size buckets, cap weighting and liquidity filters in one table.

- **Files**: 16
- **Rows**: 14,173,764
- **Size**: 179.9 MB
- **Date range**: 2011-01-04 .. 2026-12-10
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
| `total_shares` | `double` | shares | Total shares |
| `float_shares` | `double` | shares | Float shares |
| `free_float_shares` | `double` | shares | Free-float shares |
| `total_mv` | `double` | CNY | Total market value |
| `circ_mv` | `double` | CNY | Float market value |
| `turnover_rate_f` | `double` | % | Free-float turnover |
| `basis` | `string` | — | Row basis, `daily` |

## Read example

```python
import polars as pl

cap = pl.scan_parquet("reference/share_capital_daily/*.parquet")
one = (cap.filter((pl.col("symbol") == "000001.XSHE")
                  & (pl.col("date") == pl.date(2024, 6, 28)))
          .collect())
print(one)
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 512,176 | 6.2 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 566,389 | 6.5 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 564,815 | 6.6 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 570,677 | 7.0 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 570,310 | 8.2 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 642,209 | 8.1 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 743,941 | 9.0 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 817,638 | 9.8 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 885,332 | 10.7 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 946,540 | 11.9 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,062,121 | 13.3 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,171,418 | 15.2 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,258,734 | 15.7 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,293,893 | 17.1 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,313,898 | 17.3 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,253,673 | 17.2 MB | 2026-01-05 .. 2026-12-10 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
