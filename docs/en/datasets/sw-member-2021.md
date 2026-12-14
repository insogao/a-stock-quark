<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2021.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2021.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.200844

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / SW industry membership, 2021 edition

reference/sw_member_2021.parquet

# SW industry membership, 2021 edition

SW industry membership, 2021 edition at `reference/sw_member_2021.parquet` covers 1986-12-20 to 2026-11-12: 1 files, 7,766 rows, 90.4 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/sw_member_2021.parquet` is the Shenwan 2021 industry membership table: 7,766 rows with the same columns as the 2014 edition, namely level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. The 2021 edition takes effect from 2021-12-13, and newly created or split industries appear with a later `in_date`.

- **Files**: **1**
- **Rows**: **7,766**
- **Size**: **90.4 KB**
- **Date range**: **1986-12-20 .. 2026-11-12**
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
| `reference/sw_member_2021.parquet` | 7,766 | 90.4 KB | sealed |

## Known caveats

- The 2021 and 2014 editions are different taxonomies; do not concatenate. The 2014 edition is valid to about 2021-12-10 and the 2021 edition starts on 2021-12-13.
- `out_date` is inclusive on the right; null means the stock is still in that industry.
- Industries created after 2021 are not back-filled before 2021, so early-period industry coverage is thinner than in the 2014 edition.
- The taxonomy keeps being revised; use the intervals in this table as the historical record.

## Read example

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2021.parquet")
one = sw.filter(pl.col("symbol") == "000001.XSHE").sort("in_date")
print(one)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
