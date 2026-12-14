<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/name-history.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/name-history.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.200844

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Security short-name history

reference/name_history.parquet

# Security short-name history

Security short-name history at `reference/name_history.parquet` covers 2010-01-04 to 2026-09-30: 1 files, 9,611 rows, 132.4 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/name_history.parquet` records historical short names: 9,611 rows from 2010-01-04 to 2026-09-30. Each row is the observed window in which a security used a given short name; `first_seen` / `last_seen` are the dates the name was actually observed, and `boundary_uncertainty_days` states how many days the true boundary may differ.

- **Files**: **1**
- **Rows**: **9,611**
- **Size**: **132.4 KB**
- **Date range**: **2010-01-04 .. 2026-09-30**
- **File state**: **1 sealed / 0 open**

`first_seen` .. `last_seen` observation window

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `name` | `string` | — | Security short name |
| `first_seen` | `date32` | date | First date observed |
| `last_seen` | `date32` | date | Last date observed |
| `boundary_uncertainty_days` | `int32` | days | Possible boundary error |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/name_history.parquet` | 9,611 | 132.4 KB | sealed |

## Known caveats

- Windows are observation-based, not announcement-based; boundaries can be off by the days shown in `boundary_uncertainty_days`.
- Coverage starts in 2010; earlier names are not included.
- A security can have several rows, and overlapping observations can blur a boundary; pick by date when building a daily panel.
- This is not a full corporate-action history, only short-name changes.

## Read example

```python
import polars as pl

names = pl.read_parquet("reference/name_history.parquet")
one = names.filter(pl.col("symbol") == "000001.XSHE").sort("first_seen")
print(one)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
