<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/etf-1m.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/etf-1m.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](../index.html) / [Datasets](index.html) / ETF 1-minute bars (2015–2026)

etf/1m/<YYYY>/<YYYY-MM>.part-NN.parquet

# ETF 1-minute bars (2015–2026)

ETF 1-minute bars (2015–2026) covers 2015-01-05 to 2026-12-31: 234 files, 403,726,698 rows, 2.60 GB. Updated every trading day; free download, no registration.

1-minute bars for every Shanghai and Shenzhen ETF since 2015, delisted ones included: equity, bond, commodity, cross-border and money-market funds. New listings are added on their first trading day. Columns, units and symbol format are the same as the stock 1-minute bars, so the same code reads both. Files are split by month, each under 48 MB.

- **Files**: 234
- **Rows**: 403,726,698
- **Size**: 2.60 GB
- **Date range**: 2015-01-05 .. 2026-12-31
- **Updates**: Updated every trading day
- **File status**: 234 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `ts` | `int64` | milliseconds | Bar **END** time in Unix milliseconds (UTC axis; Beijing = UTC+8) |
| `symbol` | `string` | — | 6-digit code + `.XSHG` (Shanghai) / `.XSHE` (Shenzhen) |
| `open` | `double` | CNY | Raw, unadjusted price |
| `high` | `double` | CNY | Raw, unadjusted price |
| `low` | `double` | CNY | Raw, unadjusted price |
| `close` | `double` | CNY | Raw, unadjusted price |
| `volume` | `double` | units | Volume in fund units |
| `amount` | `double` | CNY | Turnover in CNY |

## Read example

```python
import polars as pl

# one month of ETF minute bars, CSI 300 ETF only
bars = pl.read_parquet("etf/1m/2024/2024-03.part-*.parquet")
one = (bars.filter(pl.col("symbol") == "510300.XSHG")
           .with_columns(pl.from_epoch("ts", time_unit="ms")
                           .dt.replace_time_zone("UTC")
                           .dt.convert_time_zone("Asia/Shanghai")
                           .alias("time")))
print(one.select("time", "open", "high", "low", "close", "volume").head())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2015 | 12 | 6,902,746 | 42.2 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 12 | 7,941,404 | 31.9 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 12 | 9,244,278 | 36.4 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 12 | 10,441,807 | 46.5 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 12 | 12,806,257 | 62.0 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 12 | 19,338,804 | 116.0 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 17 | 29,396,216 | 187.0 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 23 | 41,060,134 | 250.6 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 24 | 47,340,594 | 277.5 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 25 | 56,058,528 | 357.6 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 33 | 70,982,694 | 501.5 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 40 | 92,213,236 | 689.2 MB | 2026-01-05 .. 2026-12-31 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
