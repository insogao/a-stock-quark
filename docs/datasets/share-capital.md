<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/share-capital.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/share-capital.md
> 数据更新至: 2026-12-22 · 页面生成于: 2026-12-22 · 数据版本: v2.20261222.210026

[首页](../index.html) / [数据集](index.html) / 股本变更事件（按公告时点取数）

reference/share_capital.parquet

# 股本变更事件（按公告时点取数）

股本变更事件（按公告时点取数）：覆盖 2008-12-25 至 2026-09-30，共 1 个文件、394,914 行、4.4 MB，批量更新，免费下载，无需注册。

`reference/share_capital.parquet` 收录 394,914 条股本变更事件。每条同时保留 `ann_date`（公告日）、`available_date`（公告后首个交易日）和 `change_date`（生效日），总股本、流通股本、自由流通股本与限售股本以股为单位分列。回测时用 `available_date <= 当天日期` 筛选，就只会用到当时已经公开的数据（point-in-time）。

- **文件**: 1
- **行数**: 394,914
- **容量**: 4.4 MB
- **时间范围**: 2008-12-25 .. 2026-09-30
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

按公告日 `ann_date` 统计

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `change_date` | `date32` | 日期 | 股本变更生效日 |
| `ann_date` | `date32` | 日期 | 公告日 |
| `available_date` | `date32` | 日期 | 公告后首个交易日 |
| `total_shares` | `double` | 股 | 总股本 |
| `float_shares` | `double` | 股 | 流通股本 |
| `free_float_shares` | `double` | 股 | 自由流通股本 |
| `restricted_shares` | `double` | 股 | 限售股本 |
| `ann_after_change_days` | `int32` | 天 | 公告日相对变更日天数 |
| `is_quarter_end_row` | `bool` | — | 是否季末补录行 |
| `basis` | `string` | — | 行来源 |

## 读取示例

```python
import polars as pl

cap = pl.read_parquet("reference/share_capital.parquet")
t = pl.date(2024, 6, 28)
visible = cap.filter(pl.col("available_date") <= t)
one = (visible.filter(pl.col("symbol") == "600000.XSHG")
              .sort("available_date").tail(1))
print(one)
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/share_capital.parquet` | 394,914 | 4.4 MB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
