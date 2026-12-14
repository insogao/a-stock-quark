<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/adj-factor.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/adj-factor.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 复权因子（事件表）

stock/adj_factor/<YYYY>.parquet

# 复权因子（事件表）

复权因子（事件表）：`stock/adj_factor/<YYYY>.parquet`，覆盖 1900-01-01 至 2026-12-14，共 16 个文件、58,477 行、745.1 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），除权日更新。

`stock/adj_factor/` 是复权因子的变更事件表，不是日频表：只在某只股票发生除权除息的交易日新增一行。2011–2026 共 16 个文件、58,474 行。用法是按 `(symbol, date)` 向后 asof 对齐到日频面板，再计算后复权或前复权价格；没有新行的日期沿用最近一次变更值。

- **文件**: **16**
- **行数**: **58,477**
- **容量**: **745.1 KB**
- **时间范围**: **1900-01-01 .. 2026-12-14**
- **文件状态**: **15 sealed / 1 open**

含 2011 年前的 carry-in 占位行（`1900-01-01`）

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + `.SH` / `.SZ` / `.BJ` / `.NQ`（与行情表不同） |
| `date` | `date32` | 日期 | 因子变更日（除权除息日） |
| `adj_factor` | `double` | 倍数 | 累计因子，上市首日 = 1.0 |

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
| 2026 | 1 | 5,007 | 68.4 KB | 2026-01-05 .. 2026-12-14 |

## 已知口径与注意事项

- 这是事件表：不要按交易日直接 join，也不要线性插值；必须按 `(symbol, date)` 向后 asof 前向填充。
- 后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。两种复权都只用比值。
- 复权只作用于价格；成交量、成交额、换手率等不乘因子。
- `symbol` 后缀是 `.SH` / `.SZ` / `.BJ` / `.NQ`（如 `600000.SH`），与 1m / 1d 的 `.XSHG` / `.XSHE` / `.XBSE` 不同，这是全库唯一后缀不一致的股票类表；对齐前先映射（`.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，`.NQ` 无 v2 对应直接丢弃），或用 6 位代码做键。
- `stock/adj_factor/2011.parquet` 额外带每只股票 2010-12-31 之前的最后一行作为 carry-in，多数是 `1900-01-01` 的 1.0 占位行。
- 从未除权的股票没有因子行，按 1.0 处理；因子变更日即除权除息日，当日价格已是除权后价格。

## 读取示例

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

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
