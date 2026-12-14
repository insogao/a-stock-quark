<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Adjustment factors (event table)

stock/adj_factor/<YYYY>.parquet

# Adjustment factors (event table)

Adjustment factors (event table) at `stock/adj_factor/<YYYY>.parquet` covers 1900-01-01 to 2026-12-11: 16 files, 58,474 rows, 745.0 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated ex-dates.

`stock/adj_factor/` is a change-event table, not a daily table: a row exists only when a stock's adjustment factor changes on an ex-rights or ex-dividend day. The 2011–2026 set has 16 files and 58,474 rows. Align it to a daily panel with a backward asof join on `(symbol, date)`, then compute backward- or forward-adjusted prices; dates without a new row carry the last change forward.

- **Files**: **16**
- **Rows**: **58,474**
- **Size**: **745.0 KB**
- **Date range**: **1900-01-01 .. 2026-12-11**
- **File state**: **15 sealed / 1 open**

includes pre-2011 carry-in placeholder rows (`1900-01-01`)

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `date` | `date32` | date | Factor change date (ex-date) |
| `adj_factor` | `double` | ratio | Cumulative factor, 1.0 on listing day |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 7,824 | 63.2 KB | — |
| 2012 | 1 | 1,977 | 26.6 KB | — |
| 2013 | 1 | 1,958 | 27.4 KB | — |
| 2014 | 1 | 2,186 | 30.0 KB | — |
| 2015 | 1 | 2,508 | 33.3 KB | — |
| 2016 | 1 | 2,481 | 33.3 KB | — |
| 2017 | 1 | 3,091 | 39.7 KB | — |
| 2018 | 1 | 3,146 | 43.1 KB | — |
| 2019 | 1 | 3,060 | 41.5 KB | — |
| 2020 | 1 | 3,393 | 44.5 KB | — |
| 2021 | 1 | 3,837 | 49.7 KB | — |
| 2022 | 1 | 3,974 | 53.0 KB | — |
| 2023 | 1 | 4,036 | 54.7 KB | — |
| 2024 | 1 | 4,925 | 67.5 KB | — |
| 2025 | 1 | 5,074 | 68.9 KB | — |
| 2026 | 1 | 5,004 | 68.4 KB | — |

## Known caveats

- This is an event table: never join it by date directly or interpolate. Use a backward asof join on `(symbol, date)` and carry the last value forward.
- Backward-adjusted price = raw price x `adj_factor`; forward-adjusted price = raw price x f(t) / f(anchor date). Both are ratios only.
- Adjustment applies to prices only; volume, amount and turnover ratios are not multiplied.
- `stock/adj_factor/2011.parquet` carries each stock's last pre-2011 row as carry-in, mostly a 1.0 placeholder dated `1900-01-01`.
- A stock that never adjusted has no factor row and should be treated as 1.0. The change date is the ex-date, and that day's price is already post-adjustment.

## Read example

```python
import polars as pl

px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))
fac = pl.read_parquet("stock/adj_factor/2024.parquet").sort(["symbol", "date"])

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.select(["symbol", "date", "close", "close_hfq"]).tail())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
