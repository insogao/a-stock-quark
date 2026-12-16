<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/trade-calendar.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/trade-calendar.md
> Data through: 2026-12-15 · Page generated: 2026-12-16 · Data version: v2.20261216.180719

[Home](../index.html) / [Datasets](index.html) / Trading calendar (1990–2027)

reference/trade_calendar.parquet

# Trading calendar (1990–2027)

Trading calendar (1990–2027) covers 1990-12-19 to 2027-12-31: 1 file, 9,040 rows, 113.7 KB. Updated in batches; free download, no registration.

`reference/trade_calendar.parquet` lists all 9,040 open days from 1990-12-19 to 2027-12-31, each with the previous and next open day, which makes rebalance alignment, holding periods and date completion simple. The exchange's published future holiday schedule is included.

- **Files**: 1
- **Rows**: 9,040
- **Size**: 113.7 KB
- **Date range**: 1990-12-19 .. 2027-12-31
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `date` | `date32` | date | Calendar date |
| `is_open` | `bool` | — | Whether the market is open |
| `prev_open` | `date32` | date | Previous open day |
| `next_open` | `date32` | date | Next open day |

## Read example

```python
import polars as pl

cal = pl.read_parquet("reference/trade_calendar.parquet")
open_days = cal.filter(pl.col("is_open"))
print(open_days.tail(5))
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/trade_calendar.parquet` | 9,040 | 113.7 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
