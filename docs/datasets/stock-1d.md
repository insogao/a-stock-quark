<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/stock-1d.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/stock-1d.md
> 数据更新至: 2026-12-10 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.005535

[首页](../index.html) / [数据集](../datasets/index.html) / A 股日线（2011–2026）

stock/1d/<YYYY>.parquet

# A 股日线（2011–2026）

A 股日线（2011–2026）：`stock/1d/<YYYY>.parquet`，覆盖 2011-01-04 至 2026-12-10，共 16 个文件、14,371,980 行、253.4 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），每交易日更新。

`stock/1d/` 按年份保存全市场日线：2011–2026 共 16 个文件、14,371,980 行，覆盖 2011-01-04 至 2026-12-10。日线与 1 分钟线共用同一套 8 列 Arrow Schema，Polars 或 DuckDB 可以直接用 `**/*.parquet` 一次扫描，不需要拼接不同格式。

- **文件**: **16**
- **行数**: **14,371,980**
- **容量**: **253.4 MB**
- **时间范围**: **2011-01-04 .. 2026-12-10**
- **文件状态**: **15 sealed / 1 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `ts` | `int64` | 毫秒 | 当日 00:00（UTC）的 Unix 毫秒 |
| `symbol` | `string` | — | 6 位代码 + `.XSHG` / `.XSHE` / `.XBSE` |
| `open` | `double` | 元 | 不复权原始价 |
| `high` | `double` | 元 | 不复权原始价 |
| `low` | `double` | 元 | 不复权原始价 |
| `close` | `double` | 元 | 不复权原始价 |
| `volume` | `double` | 股 | 原始手数 ×100 已换算 |
| `amount` | `double` | 元 | 原始千元 ×1000 已换算 |

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 517,695 | 8.3 MB | — |
| 2012 | 1 | 571,411 | 9.0 MB | — |
| 2013 | 1 | 569,588 | 9.3 MB | — |
| 2014 | 1 | 575,331 | 9.6 MB | — |
| 2015 | 1 | 578,398 | 11.0 MB | — |
| 2016 | 1 | 655,448 | 12.0 MB | — |
| 2017 | 1 | 757,061 | 13.2 MB | — |
| 2018 | 1 | 827,873 | 14.2 MB | — |
| 2019 | 1 | 897,282 | 15.9 MB | — |
| 2020 | 1 | 966,493 | 17.5 MB | — |
| 2021 | 1 | 1,086,890 | 19.8 MB | — |
| 2022 | 1 | 1,180,855 | 21.1 MB | — |
| 2023 | 1 | 1,273,852 | 22.4 MB | — |
| 2024 | 1 | 1,313,795 | 23.1 MB | — |
| 2025 | 1 | 1,333,385 | 24.1 MB | — |
| 2026 | 1 | 1,266,623 | 22.8 MB | — |

## 已知口径与注意事项

- 日线 `ts` 是当日 00:00（UTC）的毫秒值，用 `pl.from_epoch("ts", time_unit="ms").dt.date()` 转成日期。
- 与 1 分钟线一样，价格为不复权原始价；复权请用 `stock/adj_factor/` 的累计因子。
- `volume` 为股、`amount` 为元，均已从原始单位换算。
- 涨跌停价不要从日线价格反推，请用 `reference/price_limits/` 与 `limit_basis`。

## 读取示例

```python
import polars as pl

px = pl.read_parquet("stock/1d/2024.parquet")
one = (px.filter(pl.col("symbol") == "000001.XSHE")
         .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
         .select(["date", "open", "high", "low", "close", "volume"]))
print(one.head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
