<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/securities-master.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/securities-master.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](../index.html) / [Datasets](index.html) / Securities master (including delisted)

reference/securities_master.parquet

# Securities master (including delisted)

Securities master (including delisted) covers 1990-12-10 to 2026-12-08: 1 file, 5,961 rows, 150.9 KB. Updated in batches; free download, no registration.

`reference/securities_master.parquet` lists 5,961 A-shares with every delisted name included. Beyond code, exchange and board, it gives listing and delisting dates, first and last bar dates, the latest short name, and the BSE-specific `pre_bse_cutoff_date` and `neeq_select_date`. Use it to define the universe and each stock's lifespan in a full-market backtest.

- **Files**: 1
- **Rows**: 5,961
- **Size**: 150.9 KB
- **Date range**: 1990-12-10 .. 2026-12-08
- **Updates**: Updated in batches
- **File status**: 1 archived

By listing date `list_date`; delisted names included.

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `code` | `string` | — | 6-digit code |
| `exchange` | `string` | — | `XSHG` / `XSHE` / `XBSE` |
| `board` | `string` | — | Board, e.g. `main` / `star` / `chinext` / `bse` |
| `list_date` | `date32` | date | Listing date |
| `delist_date` | `date32` | date | Delisting date |
| `first_bar_date` | `date32` | date | First bar date |
| `last_bar_date` | `date32` | date | Last bar date |
| `name_latest` | `string` | — | Latest short name |
| `list_date_is_first_bar` | `bool` | — | Whether listing date equals first bar date |
| `list_date_basis` | `string` | — | Basis for the listing date |
| `delist_date_basis` | `string` | — | Basis for the delisting date |
| `bse_list_date` | `date32` | date | BSE listing date |
| `bse_list_basis` | `string` | — | Basis for the BSE listing date |
| `pre_bse_cutoff_date` | `date32` | date | BSE cutoff date |
| `pre_bse_cutoff_quality` | `string` | — | Cutoff quality flag |
| `neeq_select_date` | `date32` | date | Former select-tier date |
| `delist_reason_class` | `string` | — | Delisting reason class |
| `delist_reason_title` | `string` | — | Delisting reason title |

## Read example

```python
import polars as pl

sec = pl.read_parquet("reference/securities_master.parquet")
live = sec.filter(pl.col("delist_date").is_null())
print(live.select(["symbol", "board", "list_date"]).head())
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/securities_master.parquet` | 5,961 | 150.9 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
