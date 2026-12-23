<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/chip-distribution.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/chip-distribution.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](../index.html) / [Datasets](index.html) / Chip distribution (2018–2026)

reference/chip_distribution_daily/<YYYY>.parquet

# Chip distribution (2018–2026)

Chip distribution (2018–2026) covers 2018-01-02 to 2026-12-21: 9 files, 9,750,133 rows, 58.5 MB. Updated in batches; free download, no registration.

`reference/chip_distribution_daily/` stores the daily chip distribution for every stock by year: historical cost range, the 5/15/50/85/95 cost percentiles, weighted average cost and winner rate, ready for research on holding cost, trapped and profitable positions.

- **Files**: 9
- **Rows**: 9,750,133
- **Size**: 58.5 MB
- **Date range**: 2018-01-02 .. 2026-12-21
- **Updates**: Updated in batches
- **File status**: 8 archived / 1 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `date32` | date | Trading date |
| `his_low` | `double` | CNY | Historical cost range low |
| `his_high` | `double` | CNY | Historical cost range high |
| `cost_5pct` | `double` | CNY | 5th-percentile cost |
| `cost_15pct` | `double` | CNY | 15th-percentile cost |
| `cost_50pct` | `double` | CNY | Median cost |
| `cost_85pct` | `double` | CNY | 85th-percentile cost |
| `cost_95pct` | `double` | CNY | 95th-percentile cost |
| `weight_avg` | `double` | CNY | Weighted average cost |
| `winner_rate` | `double` | % | Winner rate |

## Read example

```python
import polars as pl

chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")
one = (chip.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 12, 1)))
          .collect())
print(one.head())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2018 | 1 | 765,169 | 4.0 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 828,222 | 4.3 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 893,057 | 5.2 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,011,690 | 6.1 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,129,364 | 6.9 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,232,366 | 6.9 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,285,713 | 7.7 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,313,256 | 8.3 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,291,296 | 9.1 MB | 2026-01-05 .. 2026-12-21 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
