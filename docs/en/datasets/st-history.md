<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/st-history.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/st-history.md
> Data through: 2026-12-23 · Page generated: 2026-12-24 · Data version: v2.20261224.103225

[Home](../index.html) / [Datasets](index.html) / ST status intervals

reference/st_history.parquet

# ST status intervals

ST status intervals covers 1998-04-28 to 2026-12-09: 1 file, 2,843 rows, 45.1 KB. Updated in batches; free download, no registration.

`reference/st_history.parquet` holds 2,843 ST / *ST status intervals from 1998-04-28 to 2026-12-09. Each interval carries `st_type`, start and end dates, the announcement date, the change reason and the interval basis; `st_days_exchange_list` counts the days the interval appears in the exchange list, a direct completeness check.

- **Files**: 1
- **Rows**: 2,843
- **Size**: 45.1 KB
- **Date range**: 1998-04-28 .. 2026-12-09
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `st_type` | `string` | — | `ST` / `*ST` |
| `start_date` | `date32` | date | Interval start |
| `end_date` | `date32` | date | Interval end |
| `start_uncertainty_days` | `int32` | days | Possible start-boundary error |
| `end_uncertainty_days` | `int32` | days | Possible end-boundary error |
| `ann_date` | `date32` | date | Announcement date |
| `change_reason` | `string` | — | Change reason |
| `days_in_interval` | `int32` | days | Days in interval |
| `st_days_exchange_list` | `int32` | days | Days in exchange list |
| `interval_basis` | `string` | — | Interval basis |

## Read example

```python
import polars as pl

st = pl.read_parquet("reference/st_history.parquet")
one = st.filter(pl.col("symbol") == "600234.XSHG").sort("start_date")
print(one)
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/st_history.parquet` | 2,843 | 45.1 KB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
