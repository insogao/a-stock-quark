<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/suspensions.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/suspensions.md
> 数据更新至: 2026-12-10 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.005535

[首页](../index.html) / [数据集](../datasets/index.html) / 停牌日表（增量期）

reference/suspensions.parquet

# 停牌日表（增量期）

停牌日表（增量期）：`reference/suspensions.parquet`，覆盖 2026-10-08 至 2026-12-04，共 1 个文件、228 行、3.0 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/suspensions.parquet` 记录增量期的全天停牌：228 行，覆盖 2026-10-08 至 2026-12-04。三列分别是证券代码、停牌日期和标记依据。2026-10 起分钟线不再为停牌股票伪造零成交 bar，因此这张表是判断“没有 bar 是停牌还是缺口”的第一手依据。

- **文件**: **1**
- **行数**: **228**
- **容量**: **3.0 KB**
- **时间范围**: **2026-10-08 .. 2026-12-04**
- **文件状态**: **1 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `date` | `string` | 日期 | 停牌日期，字符串 `YYYY-MM-DD` |
| `basis` | `string` | — | 标记依据 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/suspensions.parquet` | 228 | 3.0 KB | sealed |

## 已知口径与注意事项

- `date` 以字符串存储（`YYYY-MM-DD`），读取后需要显式转日期。
- 只覆盖 2026-10 起的增量期；2011–2026-09 的停牌以 1 分钟线里的零成交平盘 bar 表示。
- 只记录全天停牌；盘中临时停牌不在本表。
- `basis` 当前为 `absent_from_bars`，表示依据是行情缺失与名单核对。

## 读取示例

```python
import polars as pl

susp = (pl.read_parquet("reference/suspensions.parquet")
          .with_columns(pl.col("date").str.to_date()))
print(susp.head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
