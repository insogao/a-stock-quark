<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/stock-1m.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/stock-1m.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / A-share 1-minute bars (2011–2026)

stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet

# A-share 1-minute bars (2011–2026)

A-share 1-minute bars (2011–2026) at `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` covers 2011-01-04 to 2026-12-14: 1,158 files, 3,511,871,083 rows, 40.53 GB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated daily.

`stock/1m/` holds the full-market 1-minute K-line history from 2011-01-04 to 2026-12-10: 1,157 Parquet files and 3,509,183,692 rows. Each row is one 1-minute bar. `ts` is the bar END time, `symbol` is a 6-digit code plus exchange suffix, and prices are raw (unadjusted). Parts are organised by year and month, and every file stays under 48 MB, which keeps automated sync and selective scans simple.

- **Files**: **1,158**
- **Rows**: **3,511,871,083**
- **Size**: **40.53 GB**
- **Date range**: **2011-01-04 .. 2026-12-14**
- **File state**: **1,153 sealed / 5 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `ts` | `int64` | milliseconds | Bar END time in Unix milliseconds (UTC axis; Beijing = UTC+8) |
| `symbol` | `string` | — | 6-digit code + `.XSHG` / `.XSHE` / `.XBSE` |
| `open` | `double` | CNY | Raw, unadjusted price |
| `high` | `double` | CNY | Raw, unadjusted price |
| `low` | `double` | CNY | Raw, unadjusted price |
| `close` | `double` | CNY | Raw, unadjusted price |
| `volume` | `double` | shares | Converted from lots (x100) |
| `amount` | `double` | CNY | Converted from thousand yuan (x1000) |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2011 | 34 | 129,294,572 | 1.33 GB | 2011-01-04 .. 2011-12-30 |
| 2012 | 35 | 141,363,611 | 1.34 GB | 2012-01-04 .. 2012-12-31 |
| 2013 | 40 | 141,627,988 | 1.50 GB | 2013-01-04 .. 2013-12-31 |
| 2014 | 42 | 149,463,621 | 1.55 GB | 2014-01-02 .. 2014-12-31 |
| 2015 | 52 | 143,967,616 | 1.85 GB | 2015-01-05 .. 2015-12-31 |
| 2016 | 54 | 168,199,443 | 1.95 GB | 2016-01-04 .. 2016-12-30 |
| 2017 | 58 | 192,577,316 | 2.10 GB | 2017-01-03 .. 2017-12-29 |
| 2018 | 64 | 206,487,595 | 2.15 GB | 2018-01-02 .. 2018-12-28 |
| 2019 | 68 | 214,196,944 | 2.41 GB | 2019-01-02 .. 2019-12-31 |
| 2020 | 84 | 229,500,926 | 2.84 GB | 2020-01-02 .. 2020-12-31 |
| 2021 | 85 | 258,914,253 | 3.12 GB | 2021-01-04 .. 2021-12-31 |
| 2022 | 86 | 283,088,963 | 3.37 GB | 2022-01-04 .. 2022-12-30 |
| 2023 | 100 | 306,752,994 | 3.51 GB | 2023-01-03 .. 2023-12-29 |
| 2024 | 113 | 316,531,328 | 3.69 GB | 2024-01-02 .. 2024-12-31 |
| 2025 | 125 | 321,744,640 | 3.91 GB | 2025-01-02 .. 2025-12-31 |
| 2026 | 118 | 308,159,273 | 3.91 GB | 2026-01-05 .. 2026-12-14 |

## Known caveats

- `ts` is the bar END time: `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and there are 241 bars per day.
- From 2011 to 2026-09, stocks suspended all day are filled with 241 zero-volume flat bars. From 2026-10 that fill stops; suspensions are listed in `reference/suspensions.parquet` and gaps are classified in `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`.
- `volume` is already converted from lots to shares (x100) and `amount` from thousand yuan to yuan (x1000), including the Beijing exchange.
- Bars are aggregated from matching snapshots, not tick-by-tick trades, so they are not suitable for order-flow or microstructure research.
- Unmapped legacy NEEQ codes carry `.NQ` and are outside the stock universe.

## Read example

```python
import polars as pl

lf = pl.scan_parquet("stock/1m/**/*.parquet")
bars = (lf.filter(pl.col("symbol") == "600000.XSHG")
          .head(10)
          .collect())
print(bars)
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
