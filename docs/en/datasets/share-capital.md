<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/share-capital.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/share-capital.md
> Data through: 2026-12-18 · Page generated: 2026-12-21 · Data version: v2.20261221.170352

[Home](../index.html) / [Datasets](index.html) / Share-capital change events (point-in-time)

reference/share_capital.parquet

# Share-capital change events (point-in-time)

Share-capital change events (point-in-time) covers 2008-12-25 to 2026-09-30: 1 file, 394,914 rows, 4.4 MB. Updated in batches; free download, no registration.

`reference/share_capital.parquet` holds 394,914 share-capital change events. Each keeps `ann_date` (announcement), `available_date` (first trading day after the announcement) and `change_date` (effective date), with total, float, free-float and restricted shares in shares. Filter with `available_date <= t` in a backtest to use only data that was public at the time (point-in-time).

- **Files**: 1
- **Rows**: 394,914
- **Size**: 4.4 MB
- **Date range**: 2008-12-25 .. 2026-09-30
- **Updates**: Updated in batches
- **File status**: 1 archived

By announcement date `ann_date`

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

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

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/share_capital.parquet` | 394,914 | 4.4 MB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
