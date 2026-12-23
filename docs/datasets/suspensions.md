<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/suspensions.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/suspensions.md
> 数据更新至: 2026-12-22 · 页面生成于: 2026-12-22 · 数据版本: v2.20261222.210026

[首页](../index.html) / [数据集](index.html) / 停牌日表（2026-10 起）

reference/suspensions.parquet

# 停牌日表（2026-10 起）

停牌日表（2026-10 起）：覆盖 2026-10-08 至 2026-12-04，共 1 个文件、228 行、3.0 KB，批量更新，免费下载，无需注册。

`reference/suspensions.parquet` 记录 2026-10 起的全天停牌日，三列分别是证券代码、停牌日期和标记依据。配合分钟线缺口分类表，可以把每一个没有 K 线的证券-日都解释清楚。

- **文件**: 1
- **行数**: 228
- **容量**: 3.0 KB
- **时间范围**: 2026-10-08 .. 2026-12-04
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
| `date` | `string` | 日期 | 停牌日期，字符串 `YYYY-MM-DD` |
| `basis` | `string` | — | 标记依据 |

## 读取示例

```python
import polars as pl

susp = (pl.read_parquet("reference/suspensions.parquet")
          .with_columns(pl.col("date").str.to_date()))
print(susp.head())
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/suspensions.parquet` | 228 | 3.0 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
