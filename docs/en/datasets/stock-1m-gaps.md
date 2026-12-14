<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/stock-1m-gaps.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/stock-1m-gaps.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / 1-minute gap classification (from 2026-10)

reference/stock_1m_gaps_2026-10_to_2026-12.parquet

# 1-minute gap classification (from 2026-10)

1-minute gap classification (from 2026-10) at `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` covers 2026-10-08 to 2026-12-07: 1 files, 492 rows, 4.6 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` classifies security-days in the incremental period that lack a full 241-bar day: 492 rows from 2026-10-08 to 2026-12-07. Categories cover full-day suspension, pre-IPO, short first-day bars and dates after the last observation, while a `bars` column records how many bars actually exist.

- **Files**: **1**
- **Rows**: **492**
- **Size**: **4.6 KB**
- **Date range**: **2026-10-08 .. 2026-12-07**
- **File state**: **1 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `string` | date | Date as a `YYYY-MM-DD` string |
| `bars` | `int32` | bars | Bars actually present |
| `classification` | `string` | — | Gap category |
| `basis` | `string` | — | Basis for the classification |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 492 | 4.6 KB | sealed |

## Known caveats

- `date` is stored as a string and needs an explicit cast.
- All 492 rows are explainable gaps; there is no unexplained gap. Four categories are used, with `basis` recording how each was determined.
- Covers 2026-10-08 to 2026-12-07 only; earlier suspensions are represented by zero-volume bars and are not listed here.
- The table explains why a day is missing; it does not reconstruct missing bars.

## Read example

```python
import polars as pl

gaps = (pl.read_parquet("reference/stock_1m_gaps_2026-10_to_2026-12.parquet")
          .group_by("classification").len().sort("len", descending=True))
print(gaps)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
