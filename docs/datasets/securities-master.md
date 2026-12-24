<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/securities-master.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/securities-master.md
> 数据更新至: 2026-12-23 · 页面生成于: 2026-12-24 · 数据版本: v2.20261224.103225

[首页](../index.html) / [数据集](index.html) / 证券主表（含退市）

reference/securities_master.parquet

# 证券主表（含退市）

证券主表（含退市）：覆盖 1990-12-10 至 2026-12-08，共 1 个文件、5,962 行、150.9 KB，批量更新，免费下载，无需注册。

`reference/securities_master.parquet` 收录 5,962 只 A 股，已退市的公司一个不少。除代码、交易所和板块外，还给出上市日、退市日、首末行情日期、最新简称，以及北交所专用的 `pre_bse_cutoff_date` 与 `neeq_select_date`。做全市场回测时，用它确定股票池和每只股票的存续区间。

- **文件**: 1
- **行数**: 5,962
- **容量**: 150.9 KB
- **时间范围**: 1990-12-10 .. 2026-12-08
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

按上市日 `list_date` 统计；含已退市证券。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `code` | `string` | — | 6 位代码 |
| `exchange` | `string` | — | `XSHG` / `XSHE` / `XBSE` |
| `board` | `string` | — | 板块，如 `main` / `star` / `chinext` / `bse` |
| `list_date` | `date32` | 日期 | 上市日 |
| `delist_date` | `date32` | 日期 | 退市日 |
| `first_bar_date` | `date32` | 日期 | 首根行情日期 |
| `last_bar_date` | `date32` | 日期 | 末根行情日期 |
| `name_latest` | `string` | — | 最新证券简称 |
| `list_date_is_first_bar` | `bool` | — | 上市日是否等于首根 bar 日 |
| `list_date_basis` | `string` | — | 上市日依据 |
| `delist_date_basis` | `string` | — | 退市日依据 |
| `bse_list_date` | `date32` | 日期 | 北交所挂牌日 |
| `bse_list_basis` | `string` | — | 北交所挂牌日依据 |
| `pre_bse_cutoff_date` | `date32` | 日期 | 北交所口径切分日 |
| `pre_bse_cutoff_quality` | `string` | — | 切分日质量标记 |
| `neeq_select_date` | `date32` | 日期 | 原精选层日期 |
| `delist_reason_class` | `string` | — | 退市原因分类 |
| `delist_reason_title` | `string` | — | 退市原因标题 |

## 读取示例

```python
import polars as pl

sec = pl.read_parquet("reference/securities_master.parquet")
live = sec.filter(pl.col("delist_date").is_null())
print(live.select(["symbol", "board", "list_date"]).head())
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/securities_master.parquet` | 5,962 | 150.9 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
