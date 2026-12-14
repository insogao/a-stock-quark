<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/bse-code-map.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/bse-code-map.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.200844

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / BSE legacy code map

reference/bse_code_map.parquet

# BSE legacy code map

BSE legacy code map at `reference/bse_code_map.parquet`: 1 files, 337 rows, 12.8 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/bse_code_map.parquet` maps 337 legacy Beijing Stock Exchange codes to current `920xxx` codes. Each row gives the old code and an alternate, the old symbol, the short name, the switch date, a `conflict` flag and the `pair_basis`, so old quotes or positions can be linked to the current `.XBSE` code.

- **Files**: **1**
- **Rows**: **337**
- **Size**: **12.8 KB**
- **Date range**: **— (mapping table)**
- **File state**: **1 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/bse_code_map.parquet` | 337 | 12.8 KB | sealed |

## Known caveats

- `switch_date` can be null because not every pair has a confirmed switch date.
- `pair_basis` records how a pair was established and `conflict` marks genuine conflicts; do not use conflicting rows directly in backtests.
- The map resolves codes only; it does not rewrite historical bars, which remain under the original code.
- `pre_bse_cutoff_date` lives in the securities master and separates the former select-tier phase.

## Read example

```python
import polars as pl

bse = pl.read_parquet("reference/bse_code_map.parquet")
print(bse.filter(pl.col("conflict")).head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
