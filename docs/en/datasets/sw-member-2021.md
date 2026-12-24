<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2021.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2021.md
> Data through: 2026-12-23 · Page generated: 2026-12-24 · Data version: v2.20261224.103225

[Home](../index.html) / [Datasets](index.html) / SW industry membership, 2021 edition

reference/sw_member_2021.parquet

# SW industry membership, 2021 edition

SW industry membership, 2021 edition covers 1986-12-20 to 2026-11-12: 1 file, 7,766 rows, 90.4 KB. Updated in batches; free download, no registration.

`reference/sw_member_2021.parquet` is the Shenwan 2021 industry membership table: 7,766 rows with the same columns as the 2014 edition, namely level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. The 2021 edition is in force from 2021-12-13, and new or split industries appear with a later `in_date`.

- **Files**: 1
- **Rows**: 7,766
- **Size**: 90.4 KB
- **Date range**: 1986-12-20 .. 2026-11-12
- **Updates**: Updated in batches
- **File status**: 1 archived

By `in_date` .. `out_date`; some older stocks keep the early `in_date` from the source industry table (earliest 1986-12-20)

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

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

## Read example

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2021.parquet")
one = sw.filter(pl.col("symbol") == "000001.XSHE").sort("in_date")
print(one)
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/sw_member_2021.parquet` | 7,766 | 90.4 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
