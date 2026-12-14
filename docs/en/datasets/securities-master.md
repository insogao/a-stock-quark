<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/securities-master.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/securities-master.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Securities master (including delisted)

reference/securities_master.parquet

# Securities master (including delisted)

Securities master (including delisted) at `reference/securities_master.parquet` covers 1990-12-10 to 2026-12-08: 1 files, 5,957 rows, 137.5 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/securities_master.parquet` is the master table of 5,957 A-share securities, delisted names included. Beyond code, exchange and board, it provides listing and delisting dates, first and last bar dates, the latest short name, and BSE-specific `pre_bse_cutoff_date` and `neeq_select_date` columns. Use it to define the universe and each security's lifespan rather than inferring listing dates from the first bar.

- **Files**: **1**
- **Rows**: **5,957**
- **Size**: **137.5 KB**
- **Date range**: **1990-12-10 .. 2026-12-08**
- **File state**: **1 sealed / 0 open**

`list_date` basis; includes delisted names, `delist_date` up to 2026-12-11

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/securities_master.parquet` | 5,957 | 137.5 KB | sealed |

## Known caveats

- Listing dates prefer the exchange record; the basis is in `list_date_basis`, and `list_date_is_first_bar` says whether it equals the first bar date.
- Rows before a BSE stock's `pre_bse_cutoff_date` belong to its former select-tier / NEEQ phase; exclude or handle them separately in backtests.
- BSE listing dates and select-tier dates differ; `bse_list_date` / `bse_list_basis` describe the former and `neeq_select_date` the latter.
- Delisting fields may be null for listed names; `delist_reason_class` / `delist_reason_title` classify the reason.
- The short name is the latest value; for historical names use `reference/name_history.parquet`.

## Read example

```python
import polars as pl

sec = pl.read_parquet("reference/securities_master.parquet")
live = sec.filter(pl.col("delist_date").is_null())
print(live.select(["symbol", "board", "list_date"]).head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
