<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/stock-1m-gaps.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/stock-1m-gaps.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-15 · 数据版本: v2.20261215.170508

[首页](../index.html) / [数据集](index.html) / 1 分钟线缺口分类（2026-10 起）

reference/stock_1m_gaps_2026-10_to_2026-12.parquet

# 1 分钟线缺口分类（2026-10 起）

1 分钟线缺口分类（2026-10 起）：覆盖 2026-10-08 至 2026-12-07，共 1 个文件、492 行、4.6 KB，批量更新，免费下载，无需注册。

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` 对 2026-10 起不足 241 根分钟线的证券-日逐一分类，492 行全部有明确解释：全天停牌、上市前、上市首日与末次出现之后，`bars` 列记录当日实际 K 线根数。

- **文件**: 1
- **行数**: 492
- **容量**: 4.6 KB
- **时间范围**: 2026-10-08 .. 2026-12-07
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

链接已含提取码 b9dp，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `date` | `string` | 日期 | 日期，字符串 `YYYY-MM-DD` |
| `bars` | `int32` | 根 | 当日实际 bar 数 |
| `classification` | `string` | — | 缺口分类 |
| `basis` | `string` | — | 判断依据 |

## 读取示例

```python
import polars as pl

gaps = (pl.read_parquet("reference/stock_1m_gaps_2026-10_to_2026-12.parquet")
          .group_by("classification").len().sort("len", descending=True))
print(gaps)
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 492 | 4.6 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
