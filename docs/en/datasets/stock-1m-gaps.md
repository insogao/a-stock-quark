<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/stock-1m-gaps.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/stock-1m-gaps.md
> Data through: 2026-12-14 · Page generated: 2026-12-15 · Data version: v2.20261215.170508

[Home](../index.html) / [Datasets](index.html) / 1-minute gap classification (from 2026-10)

reference/stock_1m_gaps_2026-10_to_2026-12.parquet

# 1-minute gap classification (from 2026-10)

1-minute gap classification (from 2026-10) covers 2026-10-08 to 2026-12-07: 1 file, 492 rows, 4.6 KB. Updated in batches; free download, no registration.

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` classifies every security-day from 2026-10 with fewer than 241 minute bars. All 492 rows are explained: full-day suspension, pre-listing, listing day or after the last appearance, and a `bars` column records how many bars the day has.

- **Files**: 1
- **Rows**: 492
- **Size**: 4.6 KB
- **Date range**: 2026-10-08 .. 2026-12-07
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `string` | date | Date as a `YYYY-MM-DD` string |
| `bars` | `int32` | bars | Bars actually present |
| `classification` | `string` | — | Gap category |
| `basis` | `string` | — | Basis for the classification |

## Read example

```python
import polars as pl

gaps = (pl.read_parquet("reference/stock_1m_gaps_2026-10_to_2026-12.parquet")
          .group_by("classification").len().sort("len", descending=True))
print(gaps)
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 492 | 4.6 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
