<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/securities-master.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/securities-master.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 证券主表（含退市）

reference/securities_master.parquet

# 证券主表（含退市）

证券主表（含退市）：`reference/securities_master.parquet`，覆盖 1990-12-10 至 2026-12-08，共 1 个文件、5,957 行、137.5 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/securities_master.parquet` 是 5,957 只 A 股证券的主表，包含已退市股票。除代码、交易所和板块外，它还给出上市日、退市日、首末 bar 日期、最新简称，以及北交所专用的 `pre_bse_cutoff_date` 与 `neeq_select_date`。做全市场面板时，用这张表确定股票池与存续区间，不要从行情首末行反推上市日。

- **文件**: **1**
- **行数**: **5,957**
- **容量**: **137.5 KB**
- **时间范围**: **1990-12-10 .. 2026-12-08**
- **文件状态**: **1 sealed / 0 open**

`list_date` 口径；含退市证券，`delist_date` 至 2026-12-11

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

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

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/securities_master.parquet` | 5,957 | 137.5 KB | sealed |

## 已知口径与注意事项

- 上市日优先采用交易所记录，具体依据写在 `list_date_basis`；`list_date_is_first_bar` 标记上市日是否等于首根 bar 日。
- 北交所股票在 `pre_bse_cutoff_date` 之前的行属于原精选层 / 新三板阶段，回测应按该列排除或单独处理。
- 北交所的挂牌日与精选层起点不同，`bse_list_date` / `bse_list_basis` 单列说明，`neeq_select_date` 是原精选层日期。
- 退市字段可能为空（仍在上市）；`delist_reason_class` / `delist_reason_title` 为退市原因分类。
- 简称是当前最新值，历史简称请用 `reference/name_history.parquet`。

## 读取示例

```python
import polars as pl

sec = pl.read_parquet("reference/securities_master.parquet")
live = sec.filter(pl.col("delist_date").is_null())
print(live.select(["symbol", "board", "list_date"]).head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
