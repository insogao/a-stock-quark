<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/share-capital.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/share-capital.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 股本变更事件（PIT）

reference/share_capital.parquet

# 股本变更事件（PIT）

股本变更事件（PIT）：`reference/share_capital.parquet`，覆盖 2008-12-25 至 2026-09-30，共 1 个文件、394,914 行、4.4 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/share_capital.parquet` 是 394,914 条股本变更事件，覆盖 2008-12-25 至 2026-09-30（`ann_date` 口径）。它保留 `ann_date`（公告日）、`available_date`（公告后首个交易日）和 `change_date`（生效日），总股本、流通股本、自由流通股本与限售股本以股为单位分开记录。

- **文件**: **1**
- **行数**: **394,914**
- **容量**: **4.4 MB**
- **时间范围**: **2008-12-25 .. 2026-09-30**
- **文件状态**: **1 sealed / 0 open**

`ann_date` 口径

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/share_capital.parquet` | 394,914 | 4.4 MB | sealed |

## 已知口径与注意事项

- 做 PIT 时用 `available_date <= t` 取当时可见版本，不要用公告日或报告期近似。
- `ann_after_change_days` 是公告日相对变更日的天数，可为负；`is_quarter_end_row` 标记季末补录行。
- B 股不在事件表中；需要全口径市值时请用 `reference/share_capital_daily/`。
- 股本单位是股，不是万股或亿元；`basis` 说明行来源。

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

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
