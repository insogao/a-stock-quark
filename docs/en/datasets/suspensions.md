<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/suspensions.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/suspensions.md
> Data through: 2026-12-23 · Page generated: 2026-12-24 · Data version: v2.20261224.103225

[Home](../index.html) / [Datasets](index.html) / Suspension days (from 2026-10)

reference/suspensions.parquet

# Suspension days (from 2026-10)

Suspension days (from 2026-10) covers 2026-10-08 to 2026-12-04: 1 file, 228 rows, 3.0 KB. Updated in batches; free download, no registration.

`reference/suspensions.parquet` lists full-day suspensions from 2026-10 in three columns: security code, suspension date and the basis for the flag. Together with the minute-gap classification, every security-day without bars is accounted for.

- **Files**: 1
- **Rows**: 228
- **Size**: 3.0 KB
- **Date range**: 2026-10-08 .. 2026-12-04
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `string` | date | Suspension date as a `YYYY-MM-DD` string |
| `basis` | `string` | — | Basis for the flag |

## Read example

```python
import polars as pl

susp = (pl.read_parquet("reference/suspensions.parquet")
          .with_columns(pl.col("date").str.to_date()))
print(susp.head())
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/suspensions.parquet` | 228 | 3.0 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
