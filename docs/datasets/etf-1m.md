<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/etf-1m.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/etf-1m.md
> 数据更新至: 2026-12-31 · 页面生成于: 2027-01-02 · 数据版本: v2.20270102.190320

[首页](../index.html) / [数据集](index.html) / ETF 1 分钟 K 线（2015–2026）

etf/1m/<YYYY>/<YYYY-MM>.part-NN.parquet

# ETF 1 分钟 K 线（2015–2026）

ETF 1 分钟 K 线（2015–2026）：覆盖 2015-01-05 至 2026-12-31，共 234 个文件、403,726,698 行、2.60 GB，每交易日更新，免费下载，无需注册。

沪深每只 ETF（含已退市）从 2015 年起的 1 分钟 K 线，股票、债券、商品、跨境、货币 ETF 都有，新上市的当天收录。列、单位和代码写法与股票 1 分钟线完全一样，同一套代码就能读。按月分文件，单个都小于 48 MB。

- **文件**: 234
- **行数**: 403,726,698
- **容量**: 2.60 GB
- **时间范围**: 2015-01-05 .. 2026-12-31
- **更新频率**: 每交易日更新
- **文件状态**: 234 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `ts` | `int64` | 毫秒 | K 线**结束**时刻的 Unix 毫秒（UTC 时间轴，北京时间 = UTC+8） |
| `symbol` | `string` | — | 6 位代码 + `.XSHG`（上交所）/ `.XSHE`（深交所） |
| `open` | `double` | 元 | 不复权原始价 |
| `high` | `double` | 元 | 不复权原始价 |
| `low` | `double` | 元 | 不复权原始价 |
| `close` | `double` | 元 | 不复权原始价 |
| `volume` | `double` | 份 | 成交量（份） |
| `amount` | `double` | 元 | 成交额（元） |

## 读取示例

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

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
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

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
