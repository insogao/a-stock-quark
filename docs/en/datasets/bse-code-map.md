<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/bse-code-map.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/bse-code-map.md
> Data through: 2026-12-14 · Page generated: 2026-12-15 · Data version: v2.20261215.170508

[Home](../index.html) / [Datasets](index.html) / BSE legacy code map

reference/bse_code_map.parquet

# BSE legacy code map

BSE legacy code map has 1 file, 337 rows, 12.8 KB. Updated in batches; free download, no registration.

`reference/bse_code_map.parquet` maps 337 legacy Beijing Stock Exchange codes to current `920xxx` codes. Each row gives the old code and an alternate, the old symbol, the short name, the switch date, a `conflict` flag and the `pair_basis`, so old quotes or positions link straight to the current `.XBSE` code.

- **Files**: 1
- **Rows**: 337
- **Size**: 12.8 KB
- **Date range**: — (mapping table)
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | Current `920xxx.XBSE` |
| `bse_code` | `string` | — | Current 6-digit code |
| `old_code` | `string` | — | Legacy code |
| `old_code_alt` | `string` | — | Alternate legacy code |
| `old_symbol` | `string` | — | Legacy symbol |
| `name` | `string` | — | Short name |
| `switch_date` | `date32` | date | Code switch date |
| `conflict` | `bool` | — | Conflict flag |
| `pair_basis` | `string` | — | Pairing basis |

## Read example

```python
import polars as pl

bse = pl.read_parquet("reference/bse_code_map.parquet")
print(bse.filter(pl.col("conflict")).head())
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/bse_code_map.parquet` | 337 | 12.8 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
