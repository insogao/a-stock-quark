<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/stock-1m.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/stock-1m.md
> Data through: 2026-12-31 · Page generated: 2026-12-31 · Data version: v2.20261231.180040

[Home](../index.html) / [Datasets](index.html) / A-share 1-minute bars (2011–2026)

stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet

# A-share 1-minute bars (2011–2026)

A-share 1-minute bars (2011–2026) covers 2011-01-04 to 2026-12-31: 1,164 files, 3,529,345,752 rows, 40.74 GB. Updated every trading day; free download, no registration.

Every 1-minute bar of every A-share, delisted names included, since 2011: 241 bars per trading day, from the `09:30` opening call-auction bar to the `15:00` closing bar. Each month is split by size into a few small files (each under 48 MB), so you can download exactly the years and months you study. Prices are raw; combine them with the adjustment factors for forward or backward adjusted prices. Suspension days up to 2026-09 appear as zero-volume flat bars; from 2026-10 they are listed in `reference/suspensions.parquet`.

- **Files**: 1,164
- **Rows**: 3,529,345,752
- **Size**: 40.74 GB
- **Date range**: 2011-01-04 .. 2026-12-31
- **Updates**: Updated every trading day
- **File status**: 1,153 archived / 11 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `ts` | `int64` | milliseconds | Bar **END** time in Unix milliseconds (UTC axis; Beijing = UTC+8); `09:30` is the call auction, 241 bars per day |
| `symbol` | `string` | — | 6-digit code + `.XSHG` (Shanghai) / `.XSHE` (Shenzhen) / `.XBSE` (Beijing) |
| `open` | `double` | CNY | Raw, unadjusted price |
| `high` | `double` | CNY | Raw, unadjusted price |
| `low` | `double` | CNY | Raw, unadjusted price |
| `close` | `double` | CNY | Raw, unadjusted price |
| `volume` | `double` | shares | Volume in shares |
| `amount` | `double` | CNY | Turnover in CNY |

## Read example

```python
import polars as pl

# one month of minute bars; each month is split into a few part files
bars = pl.read_parquet("stock/1m/2024/2024-03.part-00.parquet")
one = (bars.filter(pl.col("symbol") == "600000.XSHG")
           .with_columns(pl.from_epoch("ts", time_unit="ms")
                           .dt.replace_time_zone("UTC")
                           .dt.convert_time_zone("Asia/Shanghai")
                           .alias("bar_end")))   # ts = bar END time
print(one.head(5))
```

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
| 2026 | 124 | 325,633,942 | 4.12 GB | 2026-01-05 .. 2026-12-31 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
