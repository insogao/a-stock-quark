<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/bse-code-map.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/bse-code-map.md
> 数据更新至: 2026-12-22 · 页面生成于: 2026-12-22 · 数据版本: v2.20261222.210026

[首页](../index.html) / [数据集](index.html) / 北交所旧代码映射

reference/bse_code_map.parquet

# 北交所旧代码映射

北交所旧代码映射：共 1 个文件、337 行、12.8 KB，批量更新，免费下载，无需注册。

`reference/bse_code_map.parquet` 提供 337 对北交所旧代码到现行 `920xxx` 代码的映射，每行给出旧代码与备选旧代码、旧 symbol、简称、切换日、`conflict` 标记和 `pair_basis`，旧行情、旧持仓的代码一查就能接到现行 `.XBSE` 代码上。

- **文件**: 1
- **行数**: 337
- **容量**: 12.8 KB
- **时间范围**: —（映射表）
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 现行 `920xxx.XBSE` |
| `bse_code` | `string` | — | 现行 6 位代码 |
| `old_code` | `string` | — | 旧代码 |
| `old_code_alt` | `string` | — | 备选旧代码 |
| `old_symbol` | `string` | — | 旧 symbol |
| `name` | `string` | — | 证券简称 |
| `switch_date` | `date32` | 日期 | 代码切换日 |
| `conflict` | `bool` | — | 是否存在冲突 |
| `pair_basis` | `string` | — | 配对依据 |

## 读取示例

```python
import polars as pl

bse = pl.read_parquet("reference/bse_code_map.parquet")
print(bse.filter(pl.col("conflict")).head())
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/bse_code_map.parquet` | 337 | 12.8 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
