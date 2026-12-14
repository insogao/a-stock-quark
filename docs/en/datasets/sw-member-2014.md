<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2014.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2014.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / SW industry membership, 2014 edition

reference/sw_member_2014.parquet

# SW industry membership, 2014 edition

SW industry membership, 2014 edition at `reference/sw_member_2014.parquet` covers 1990-12-10 to 2021-12-13: 1 files, 6,175 rows, 74.4 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated frozen.

`reference/sw_member_2014.parquet` is the Shenwan 2014 industry membership table: 6,175 rows with level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. It covers historical membership from 1990-12-10 to 2021-12-13; a null `out_date` means the stock is still in that industry.

- **Files**: **1**
- **Rows**: **6,175**
- **Size**: **74.4 KB**
- **Date range**: **1990-12-10 .. 2021-12-13**
- **File state**: **1 sealed / 0 open**

`in_date` .. `out_date` basis

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `l1_code` | `string` | — | Level-1 code |
| `l1_name` | `string` | — | Level-1 name |
| `l2_code` | `string` | — | Level-2 code |
| `l2_name` | `string` | — | Level-2 name |
| `l3_code` | `string` | — | Level-3 code |
| `l3_name` | `string` | — | Level-3 name |
| `in_date` | `date32` | date | Membership start |
| `out_date` | `date32` | date | Membership end (inclusive) |
| `sw_version` | `string` | — | Taxonomy version |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/sw_member_2014.parquet` | 6,175 | 74.4 KB | sealed |

## Known caveats

- The 2014 and 2021 editions are different taxonomies; do not concatenate them. Pick one by date.
- `out_date` is inclusive on the right; null means the stock is still in that industry.
- A stock should have one level-3 industry on any given date; reclassifications appear as multiple intervals.
- Industry taxonomies get revised; treat the intervals in this table as the historical record.

## Read example

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2014.parquet")
one = sw.filter(pl.col("symbol") == "600000.XSHG").sort("in_date")
print(one)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
