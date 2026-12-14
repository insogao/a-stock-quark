<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/adj-factor.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Adjustment factors (event table)

stock/adj_factor/<YYYY>.parquet

# Adjustment factors (event table)

Adjustment factors (event table) at `stock/adj_factor/<YYYY>.parquet` covers 1900-01-01 to 2026-12-14: 16 files, 58,477 rows, 745.1 KB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated ex-dates.

`stock/adj_factor/` is a change-event table, not a daily table: a row exists only when a stock's adjustment factor changes on an ex-rights or ex-dividend day. The 2011–2026 set has 16 files and 58,474 rows. Align it to a daily panel with a backward asof join on `(symbol, date)`, then compute backward- or forward-adjusted prices; dates without a new row carry the last change forward.

- **Files**: **16**
- **Rows**: **58,477**
- **Size**: **745.1 KB**
- **Date range**: **1900-01-01 .. 2026-12-14**
- **File state**: **15 sealed / 1 open**

includes pre-2011 carry-in placeholder rows (`1900-01-01`)

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + `.SH` / `.SZ` / `.BJ` / `.NQ` (unlike the bar tables) |
| `date` | `date32` | date | Factor change date (ex-date) |
| `adj_factor` | `double` | ratio | Cumulative factor, 1.0 on listing day |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 7,824 | 63.2 KB | 1900-01-01 .. 2011-12-29 |
| 2012 | 1 | 1,977 | 26.6 KB | 2012-01-05 .. 2012-12-31 |
| 2013 | 1 | 1,958 | 27.4 KB | 2013-01-04 .. 2013-12-24 |
| 2014 | 1 | 2,186 | 30.0 KB | 2014-01-06 .. 2014-12-31 |
| 2015 | 1 | 2,508 | 33.3 KB | 2015-01-06 .. 2015-12-31 |
| 2016 | 1 | 2,481 | 33.3 KB | 2016-01-06 .. 2016-12-30 |
| 2017 | 1 | 3,091 | 39.7 KB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 3,146 | 43.1 KB | 2018-01-03 .. 2018-12-28 |
| 2019 | 1 | 3,060 | 41.5 KB | 2019-01-03 .. 2019-12-31 |
| 2020 | 1 | 3,393 | 44.5 KB | 2020-01-03 .. 2020-12-31 |
| 2021 | 1 | 3,837 | 49.7 KB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 3,974 | 53.0 KB | 2022-01-05 .. 2022-12-30 |
| 2023 | 1 | 4,036 | 54.7 KB | 2023-01-06 .. 2023-12-29 |
| 2024 | 1 | 4,925 | 67.5 KB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 5,074 | 68.9 KB | 2025-01-03 .. 2025-12-31 |
| 2026 | 1 | 5,007 | 68.4 KB | 2026-01-05 .. 2026-12-14 |

## Known caveats

- This is an event table: never join it by date directly or interpolate. Use a backward asof join on `(symbol, date)` and carry the last value forward.
- Backward-adjusted price = raw price x `adj_factor`; forward-adjusted price = raw price x f(t) / f(anchor date). Both are ratios only.
- Adjustment applies to prices only; volume, amount and turnover ratios are not multiplied.
- `symbol` uses `.SH` / `.SZ` / `.BJ` / `.NQ` (e.g. `600000.SH`), not the `.XSHG` / `.XSHE` / `.XBSE` of the 1m / 1d bars: this is the only stock table with a different suffix. Map it first (`.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE`, drop `.NQ`, which has no v2 counterpart) or join on the 6-digit code.
- `stock/adj_factor/2011.parquet` carries each stock's last pre-2011 row as carry-in, mostly a 1.0 placeholder dated `1900-01-01`.
- A stock that never adjusted has no factor row and should be treated as 1.0. The change date is the ex-date, and that day's price is already post-adjustment.

## Read example

```python
import polars as pl

# Bars use .XSHG/.XSHE/.XBSE, factors use .SH/.SZ/.BJ/.NQ: map suffixes or join on the 6-digit code.
SUFFIX = dict(SH="XSHG", SZ="XSHE", BJ="XBSE")
def to_v2_symbol(symbol: str):
    code, suf = symbol.rsplit(".", 1)
    return code + "." + SUFFIX[suf] if suf in SUFFIX else None  # .NQ dropped
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"),
                      pl.col("symbol").str.slice(0, 6).alias("code"))
        .sort(["code", "date"]))
fac = (pl.read_parquet("stock/adj_factor/2024.parquet")
         .with_columns(pl.col("symbol").str.slice(0, 6).alias("code"))
         .sort(["code", "date"]))

px = (px.join_asof(fac, on="date", by="code", strategy="backward")
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.select(["symbol", "date", "close", "close_hfq"]).tail())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
