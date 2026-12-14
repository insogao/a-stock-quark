<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/chip-distribution.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/chip-distribution.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Chip distribution (2018–2026)

reference/chip_distribution_daily/<YYYY>.parquet

# Chip distribution (2018–2026)

Chip distribution (2018–2026) at `reference/chip_distribution_daily/<YYYY>.parquet` covers 2018-01-02 to 2026-12-11: 9 files, 9,716,691 rows, 58.4 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/chip_distribution_daily/` stores daily chip distribution by year: 9 files and 9,716,691 rows for 2018–2026. One row is one stock-day with the historical cost range, the 5/15/50/85/95 cost percentiles, the weighted average cost and the winner rate, useful for cross-sectional work on holding cost and trapped positions.

- **Files**: **9**
- **Rows**: **9,716,691**
- **Size**: **58.4 MB**
- **Date range**: **2018-01-02 .. 2026-12-11**
- **File state**: **9 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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
| 2026 | 1 | 1,257,854 | 8.9 MB | 2026-01-05 .. 2026-12-11 |

## Known caveats

- **321 codes have no distribution rows at all**; they are absent, not null. Use an inner join or mark the missing names when aligning to the full market.
- `winner_rate` is a percentage; cost prices and weighted average cost are in CNY.
- Coverage starts in 2018; earlier years are unavailable.
- One row per stock-day; dates with a suspension or no distribution may be missing entirely.

## Read example

```python
import polars as pl

chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")
one = (chip.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 12, 1)))
          .collect())
print(one.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
