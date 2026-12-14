<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/share-capital.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/share-capital.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Share-capital change events (PIT)

reference/share_capital.parquet

# Share-capital change events (PIT)

Share-capital change events (PIT) at `reference/share_capital.parquet` covers 2008-12-25 to 2026-09-30: 1 files, 394,914 rows, 4.4 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/share_capital.parquet` holds 394,914 share-capital change events from 2008-12-25 to 2026-09-30 (by `ann_date`). It keeps `ann_date` (announcement), `available_date` (first trading day after the announcement) and `change_date` (effective date), with total, float, free-float and restricted shares recorded separately in shares.

- **Files**: **1**
- **Rows**: **394,914**
- **Size**: **4.4 MB**
- **Date range**: **2008-12-25 .. 2026-09-30**
- **File state**: **1 sealed / 0 open**

`ann_date` basis

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `change_date` | `date32` | date | Effective change date |
| `ann_date` | `date32` | date | Announcement date |
| `available_date` | `date32` | date | First trading day after announcement |
| `total_shares` | `double` | shares | Total shares |
| `float_shares` | `double` | shares | Float shares |
| `free_float_shares` | `double` | shares | Free-float shares |
| `restricted_shares` | `double` | shares | Restricted shares |
| `ann_after_change_days` | `int32` | days | Announcement offset from change date |
| `is_quarter_end_row` | `bool` | — | Quarter-end row flag |
| `basis` | `string` | — | Row basis |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/share_capital.parquet` | 394,914 | 4.4 MB | sealed |

## Known caveats

- For point-in-time use, filter with `available_date <= t`; do not approximate with the announcement date or a reporting period.
- `ann_after_change_days` is the announcement date relative to the change date and can be negative; `is_quarter_end_row` flags quarter-end rows.
- B shares are absent from the event table; use `reference/share_capital_daily/` for market-wide values.
- Share counts are in shares, not ten-thousands or billions; `basis` records the row source.

## Read example

```python
import polars as pl

cap = pl.read_parquet("reference/share_capital.parquet")
t = pl.date(2024, 6, 28)
visible = cap.filter(pl.col("available_date") <= t)
one = (visible.filter(pl.col("symbol") == "600000.XSHG")
              .sort("available_date").tail(1))
print(one)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
