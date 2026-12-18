<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/name-history.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/name-history.md
> Data through: 2026-12-18 · Page generated: 2026-12-18 · Data version: v2.20261218.170715

[Home](../index.html) / [Datasets](index.html) / Security short-name history

reference/name_history.parquet

# Security short-name history

Security short-name history covers 2010-01-04 to 2026-09-30: 1 file, 9,611 rows, 132.4 KB. Updated in batches; free download, no registration.

`reference/name_history.parquet` records every short name a security has used and when, 9,611 rows in total. `first_seen` / `last_seen` are the first and last dates the name appeared, and `boundary_uncertainty_days` gives the boundary tolerance, useful for spotting ST renames and restructurings.

- **Files**: 1
- **Rows**: 9,611
- **Size**: 132.4 KB
- **Date range**: 2010-01-04 .. 2026-09-30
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
| `name` | `string` | — | Security short name |
| `first_seen` | `date32` | date | First date observed |
| `last_seen` | `date32` | date | Last date observed |
| `boundary_uncertainty_days` | `int32` | days | Possible boundary error |

## Read example

```python
import polars as pl

names = pl.read_parquet("reference/name_history.parquet")
one = names.filter(pl.col("symbol") == "000001.XSHE").sort("first_seen")
print(one)
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/name_history.parquet` | 9,611 | 132.4 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
