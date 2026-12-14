<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/stock-1m-gaps.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/stock-1m-gaps.md
> 数据更新至: 2026-12-10 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.005535

[首页](../index.html) / [数据集](../datasets/index.html) / 1m 缺口分类（2026-10 起）

reference/stock_1m_gaps_2026-10_to_2026-12.parquet

# 1m 缺口分类（2026-10 起）

1m 缺口分类（2026-10 起）：`reference/stock_1m_gaps_2026-10_to_2026-12.parquet`，覆盖 2026-10-08 至 2026-12-07，共 1 个文件、492 行、4.6 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` 对增量期没有完整 241 根分钟线的证券-日给出分类：492 行，覆盖 2026-10-08 至 2026-12-07。分类包括全天停牌、上市前、首日短 bar 和末次出现之后，另有一列 `bars` 记录当日实际 bar 数，用来说明缺口是否可解释。

- **文件**: **1**
- **行数**: **492**
- **容量**: **4.6 KB**
- **时间范围**: **2026-10-08 .. 2026-12-07**
- **文件状态**: **1 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `date` | `string` | 日期 | 日期，字符串 `YYYY-MM-DD` |
| `bars` | `int32` | 根 | 当日实际 bar 数 |
| `classification` | `string` | — | 缺口分类 |
| `basis` | `string` | — | 判断依据 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 492 | 4.6 KB | sealed |

## 已知口径与注意事项

- `date` 以字符串存储，读取后需转日期。
- 492 条全部为可解释缺口，没有未解释的真实缺口；分类共 4 类，另用 `basis` 说明判断依据。
- 只覆盖 2026-10-08 至 2026-12-07；更早的停牌用零成交 bar 表示，不在这张表里。
- 这张表说明“为什么缺”，不能补出缺失的 bar。

## 读取示例

```python
import polars as pl

gaps = (pl.read_parquet("reference/stock_1m_gaps_2026-10_to_2026-12.parquet")
          .group_by("classification").len().sort("len", descending=True))
print(gaps)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
