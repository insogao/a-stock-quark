<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/name-history.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/name-history.md
> 数据更新至: 2026-12-10 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.005535

[首页](../index.html) / [数据集](../datasets/index.html) / 证券简称变更

reference/name_history.parquet

# 证券简称变更

证券简称变更：`reference/name_history.parquet`，覆盖 2010-01-04 至 2026-09-30，共 1 个文件、9,611 行、132.4 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/name_history.parquet` 记录证券简称的历史区间：9,611 行，覆盖 2010-01-04 至 2026-09-30。每行是某只证券使用某个简称的观测区间，`first_seen` / `last_seen` 是实际观察到该简称的首末日期，`boundary_uncertainty_days` 说明边界可能提前或延后的天数。

- **文件**: **1**
- **行数**: **9,611**
- **容量**: **132.4 KB**
- **时间范围**: **2010-01-04 .. 2026-09-30**
- **文件状态**: **1 sealed / 0 open**

`first_seen` .. `last_seen` 观测区间

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `name` | `string` | — | 证券简称 |
| `first_seen` | `date32` | 日期 | 首次观测到该简称 |
| `last_seen` | `date32` | 日期 | 末次观测到该简称 |
| `boundary_uncertainty_days` | `int32` | 天 | 区间边界可能误差 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/name_history.parquet` | 9,611 | 132.4 KB | sealed |

## 已知口径与注意事项

- 区间是观测口径，不是公告口径；边界可能有误差，见 `boundary_uncertainty_days`。
- 只覆盖 2010 年起，更早的简称不在表内。
- 一只证券可以有多行；同一日期可能因观测重叠出现边界模糊，做逐日面板时需按日期选取。
- 本表不是完整的公司行为历史，只记录简称变化。

## 读取示例

```python
import polars as pl

names = pl.read_parquet("reference/name_history.parquet")
one = names.filter(pl.col("symbol") == "000001.XSHE").sort("first_seen")
print(one)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
