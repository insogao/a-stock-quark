<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/suspensions.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/suspensions.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Suspension days (incremental period)

reference/suspensions.parquet

# Suspension days (incremental period)

Suspension days (incremental period) at `reference/suspensions.parquet` covers 2026-10-08 to 2026-12-04: 1 files, 228 rows, 3.0 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/suspensions.parquet` records full-day suspensions in the incremental period: 228 rows from 2026-10-08 to 2026-12-04. Its three columns are the security code, the suspension date and the basis for the flag. From 2026-10 the 1-minute feed no longer fabricates zero-volume bars for suspended stocks, so this table is the first reference for telling a suspension apart from a data gap.

- **Files**: **1**
- **Rows**: **228**
- **Size**: **3.0 KB**
- **Date range**: **2026-10-08 .. 2026-12-04**
- **File state**: **1 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `string` | date | Suspension date as a `YYYY-MM-DD` string |
| `basis` | `string` | — | Basis for the flag |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/suspensions.parquet` | 228 | 3.0 KB | sealed |

## Known caveats

- `date` is stored as a string (`YYYY-MM-DD`); cast it explicitly after reading.
- Covers the incremental period from 2026-10 only; 2011–2026-09 suspensions appear as zero-volume flat 1-minute bars.
- Full-day suspensions only; intraday halts are not listed.
- `basis` is currently `absent_from_bars`, meaning the flag is based on missing bars checked against the roster.

## Read example

```python
import polars as pl

susp = (pl.read_parquet("reference/suspensions.parquet")
          .with_columns(pl.col("date").str.to_date()))
print(susp.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
