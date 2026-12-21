<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/name-history.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/name-history.md
> 数据更新至: 2026-12-18 · 页面生成于: 2026-12-21 · 数据版本: v2.20261221.170352

[首页](../index.html) / [数据集](index.html) / 证券简称变更

reference/name_history.parquet

# 证券简称变更

证券简称变更：覆盖 2010-01-04 至 2026-09-30，共 1 个文件、9,611 行、132.4 KB，批量更新，免费下载，无需注册。

`reference/name_history.parquet` 记录每只证券用过的简称及其使用区间，共 9,611 行。`first_seen` / `last_seen` 是该简称首次和末次出现的日期，`boundary_uncertainty_days` 给出边界的误差天数，适合识别 ST 改名、更名重组等事件。

- **文件**: 1
- **行数**: 9,611
- **容量**: 132.4 KB
- **时间范围**: 2010-01-04 .. 2026-09-30
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `name` | `string` | — | 证券简称 |
| `first_seen` | `date32` | 日期 | 首次观测到该简称 |
| `last_seen` | `date32` | 日期 | 末次观测到该简称 |
| `boundary_uncertainty_days` | `int32` | 天 | 区间边界可能误差 |

## 读取示例

```python
import polars as pl

names = pl.read_parquet("reference/name_history.parquet")
one = names.filter(pl.col("symbol") == "000001.XSHE").sort("first_seen")
print(one)
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/name_history.parquet` | 9,611 | 132.4 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
