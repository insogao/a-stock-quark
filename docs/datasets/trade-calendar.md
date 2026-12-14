<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/trade-calendar.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/trade-calendar.md
> 数据更新至: 2026-12-10 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.005535

[首页](../index.html) / [数据集](../datasets/index.html) / 交易日历（1990–2027）

reference/trade_calendar.parquet

# 交易日历（1990–2027）

交易日历（1990–2027）：`reference/trade_calendar.parquet`，覆盖 1990-12-19 至 2027-12-31，共 1 个文件、9,040 行、113.7 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/trade_calendar.parquet` 是一张 4 列的交易日历，覆盖 1990-12-19 至 2027-12-31，共 9,040 个开市日。每行给出该日期是否为开市日，以及前一个和后一个开市日，便于回测中对齐调仓日、计算持有期和补齐缺失日期。

- **文件**: **1**
- **行数**: **9,040**
- **容量**: **113.7 KB**
- **时间范围**: **1990-12-19 .. 2027-12-31**
- **文件状态**: **1 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `date` | `date32` | 日期 | 日历日期 |
| `is_open` | `bool` | — | 是否开市日 |
| `prev_open` | `date32` | 日期 | 前一个开市日 |
| `next_open` | `date32` | 日期 | 后一个开市日 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/trade_calendar.parquet` | 9,040 | 113.7 KB | sealed |

## 已知口径与注意事项

- 未来日期是交易所计划，不是既成事实；回测时仍应加 `date <= t` 保护。
- 表只有 4 列，不含半天交易、临时休市等特殊安排。
- `prev_open` / `next_open` 在边界处可能为 null。

## 读取示例

```python
import polars as pl

cal = pl.read_parquet("reference/trade_calendar.parquet")
open_days = cal.filter(pl.col("is_open"))
print(open_days.tail(5))
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
