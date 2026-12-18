<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/adj-factor.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/adj-factor.md
> 数据更新至: 2026-12-18 · 页面生成于: 2026-12-18 · 数据版本: v2.20261218.170715

[首页](../index.html) / [数据集](index.html) / 复权因子（除权除息事件）

stock/adj_factor/<YYYY>.parquet

# 复权因子（除权除息事件）

复权因子（除权除息事件）：覆盖 1900-01-01 至 2026-12-18，共 16 个文件、58,511 行、745.5 KB，每交易日更新（有除权除息时新增记录），免费下载，无需注册。

复权因子按除权除息事件记录：某只股票在某天除权除息，就新增一行累计因子，一年一个文件、全部加起来不到 1 MB。读取全部年份，按股票和日期向前匹配最近一次除权记录（即 backward asof），就得到任意一天的因子：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。因子文件的代码后缀是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，行情表中没有对应代码，映射时丢弃），用 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE` 映射到行情的 `.XSHG` / `.XSHE` / `.XBSE`，下面的示例代码已包含映射。

- **文件**: 16
- **行数**: 58,511
- **容量**: 745.5 KB
- **时间范围**: 1900-01-01 .. 2026-12-18
- **更新频率**: 每交易日更新（有除权除息时新增记录）
- **文件状态**: 15 已归档 / 1 更新中

起始日期 1900-01-01 是初始结转行：2011 年文件为每只股票带上 2011 年之前的最后一次因子（多为 1.0），保证从 2011 年第一天起就能查到复权因子。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

链接已含提取码 b9dp，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`），映射到行情的 `.XSHG` / `.XSHE` / `.XBSE` |
| `date` | `date32` | 日期 | 除权除息日（因子生效日） |
| `adj_factor` | `double` | 倍数 | 累计因子，上市首日 = 1.0 |

## 读取示例

```python
import polars as pl

# daily bars for one year
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# factors: read ALL years and map .SH/.SZ/.BJ -> .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\.SH$", ".XSHG")
                         .str.replace(r"\.SZ$", ".XSHE")
                         .str.replace(r"\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG")
        .select(["symbol", "date", "close", "adj_factor", "close_hfq"]).tail())
```

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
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
| 2026 | 1 | 5,041 | 68.8 KB | 2026-01-05 .. 2026-12-18 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
