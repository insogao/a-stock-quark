<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2014.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/sw-member-2014.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](../index.html) / [Datasets](index.html) / SW industry membership, 2014 edition

reference/sw_member_2014.parquet

# SW industry membership, 2014 edition

SW industry membership, 2014 edition covers 1990-12-10 to 2021-12-13: 1 file, 6,175 rows, 74.4 KB. Historical edition (succeeded by the 2021 edition from 2021-12); free download, no registration.

`reference/sw_member_2014.parquet` is the Shenwan 2014 industry membership table: 6,175 rows with level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`, the full membership history while the 2014 edition was in force. From 2021-12-13 use the 2021 edition.

- **Files**: 1
- **Rows**: 6,175
- **Size**: 74.4 KB
- **Date range**: 1990-12-10 .. 2021-12-13
- **Updates**: Historical edition (succeeded by the 2021 edition from 2021-12)
- **File status**: 1 archived

By `in_date` .. `out_date`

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

sw = pl.read_parquet("reference/sw_member_2014.parquet")
one = sw.filter(pl.col("symbol") == "600000.XSHG").sort("in_date")
print(one)
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/sw_member_2014.parquet` | 6,175 | 74.4 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
