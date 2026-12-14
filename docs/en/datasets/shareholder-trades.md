<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/shareholder-trades.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/shareholder-trades.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.200844

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Shareholder increases and decreases

reference/shareholder_trades.parquet

# Shareholder increases and decreases

Shareholder increases and decreases at `reference/shareholder_trades.parquet` covers 2010-01-04 to 2026-12-10: 2 files, 710,516 rows, 12.6 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/shareholder_trades.parquet` contains 355,258 shareholder increase/decrease filing details from 2010-01-04 to 2026-12-10. One row is one filing detail with the holder name and type, the direction (`increase` or `decrease`), shares and ratio changed, post-trade holdings and ratio, average price and total shares.

- **Files**: **2**
- **Rows**: **710,516**
- **Size**: **12.6 MB**
- **Date range**: **2010-01-04 .. 2026-12-10**
- **File state**: **2 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `ann_date` | `date32` | date | Announcement date |
| `holder_name` | `string` | — | Holder name |
| `holder_type` | `string` | — | Holder type |
| `direction` | `string` | — | `increase` / `decrease` |
| `change_shares` | `double` | shares | Shares changed |
| `change_ratio` | `double` | % | Ratio changed |
| `after_shares` | `double` | shares | Holding after the change |
| `after_ratio` | `double` | % | Holding ratio after |
| `avg_price` | `double` | CNY | Average price, may be null |
| `total_shares` | `double` | shares | Total shares |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/shareholder_trades.parquet` | 355,258 | 6.3 MB | sealed |
| `reference/shareholder_trades.parquet` | 355,258 | 6.3 MB | sealed |

## Known caveats

- `change_ratio` / `after_ratio` are percentages; `change_shares` / `after_shares` / `total_shares` are in shares.
- `avg_price` can be null when no average price was disclosed; do not fill it with zero.
- One row is one filing detail, not one stock-day; a filing may contain several holder rows.
- For point-in-time use, filter with `ann_date <= t`; actual post-filing executions are not in this table.

## Read example

```python
import polars as pl

tr = pl.read_parquet("reference/shareholder_trades.parquet")
one = tr.filter(pl.col("symbol") == "600000.XSHG").sort("ann_date")
print(one.tail())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
