<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/st-history.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/st-history.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / ST status intervals

reference/st_history.parquet

# ST status intervals

ST status intervals at `reference/st_history.parquet` covers 1998-04-28 to 2026-12-10: 1 files, 2,843 rows, 45.1 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/st_history.parquet` holds 2,843 ST / *ST status intervals from 1998-04-28 to 2026-12-10. Each interval carries `st_type`, start and end dates, the announcement date, the name-change reason and the basis for the interval; `st_days_exchange_list` is the number of days the interval covers in the exchange list, useful for checking completeness.

- **Files**: **1**
- **Rows**: **2,843**
- **Size**: **45.1 KB**
- **Date range**: **1998-04-28 .. 2026-12-10**
- **File state**: **1 sealed / 0 open**

Status interval start and end

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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

## File and coverage

| Path | Rows | Size | File state |
| --- | --- | --- | --- |
| `reference/st_history.parquet` | 2,843 | 45.1 KB | sealed |

## Known caveats

- Intervals can overlap or abut name-change records; evaluate by date instead of assuming exclusivity.
- `ann_date` is the announcement date and may precede the effective date; `interval_basis` records the source of the interval.
- Where exchange-list days and interval days differ, both columns are kept so you can choose a convention.
- This table is not a substitute for the original risk-warning notices.

## Read example

```python
import polars as pl

st = pl.read_parquet("reference/st_history.parquet")
one = st.filter(pl.col("symbol") == "600000.XSHG").sort("start_date")
print(one)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
