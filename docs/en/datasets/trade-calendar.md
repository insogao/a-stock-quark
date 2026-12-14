<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/trade-calendar.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/trade-calendar.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Trading calendar (1990–2027)

reference/trade_calendar.parquet

# Trading calendar (1990–2027)

Trading calendar (1990–2027) at `reference/trade_calendar.parquet` covers 1990-12-19 to 2027-12-31: 1 files, 9,040 rows, 113.7 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/trade_calendar.parquet` is a four-column trading calendar covering 1990-12-19 to 2027-12-31 with 9,040 open days. Each row says whether the date is open and gives the previous and next open day, which simplifies rebalance alignment, holding-period maths and date completion in backtests.

- **Files**: **1**
- **Rows**: **9,040**
- **Size**: **113.7 KB**
- **Date range**: **1990-12-19 .. 2027-12-31**
- **File state**: **1 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `date` | `date32` | date | Calendar date |
| `is_open` | `bool` | — | Whether the market is open |
| `prev_open` | `date32` | date | Previous open day |
| `next_open` | `date32` | date | Next open day |

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/trade_calendar.parquet` | 9,040 | 113.7 KB | sealed |

## Known caveats

- Future dates are the published exchange plan, not history; keep a `date <= t` guard in backtests.
- The table has four columns only and does not encode half-days or ad-hoc closures.
- `prev_open` / `next_open` may be null at the boundaries.

## Read example

```python
import polars as pl

cal = pl.read_parquet("reference/trade_calendar.parquet")
open_days = cal.filter(pl.col("is_open"))
print(open_days.tail(5))
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
