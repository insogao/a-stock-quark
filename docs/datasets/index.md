<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/ -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/index.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / 数据集

# 数据集

本索引包含 20 个数据集：5 个行情 / 指数数据集与 15 张参考表，全树 1,393 个文件、41.51 GB；1 分钟线与日线覆盖 2011-01-04 至 2026-12-14。下载在夸克网盘 v2 分享（提取码 b9dp），每个交易日更新。

20 个数据集：5 个行情 / 指数数据集和 15 张参考表。逐个给出字段、单位、分年覆盖与已知口径。

筛选数据集（名称、路径、关键字）

显示 20 / 20 个数据集

| 数据集 | 路径 | 时间范围 | 行数 | 文件数 | 更新 | 详情 |
| --- | --- | --- | --- | --- | --- | --- |
| [A 股 1 分钟 K 线（2011–2026）](stock-1m.html) | `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2011-01-04 .. 2026-12-14 | 3,511,871,083 | 1,158 | 每交易日 | [详情](stock-1m.html) |
| [A 股日线（2011–2026）](stock-1d.html) | `stock/1d/<YYYY>.parquet` | 2011-01-04 .. 2026-12-14 | 14,383,131 | 16 | 每交易日 | [详情](stock-1d.html) |
| [复权因子（事件表）](adj-factor.html) | `stock/adj_factor/<YYYY>.parquet` | 1900-01-01 .. 2026-12-14 | 58,477 | 16 | 除权日 | [详情](adj-factor.html) |
| [宽基指数日线（9 个指数）](index-1d.html) | `index/1d/<code>.parquet` | 2005-01-04 .. 2026-12-11 | 39,356 | 9 | 随发布 | [详情](index-1d.html) |
| [宽基指数分钟线（6 个指数）](index-1m.html) | `index/1m/<code>/<YYYY>.parquet` | 2011-01-04 .. 2026-11-30 | 4,766,016 | 82 | 随发布 | [详情](index-1m.html) |
| [交易日历（1990–2027）](trade-calendar.html) | `reference/trade_calendar.parquet` | 1990-12-19 .. 2027-12-31 | 9,040 | 1 | 随发布 | [详情](trade-calendar.html) |
| [证券主表（含退市）](securities-master.html) | `reference/securities_master.parquet` | 1990-12-10 .. 2026-12-08 | 5,957 | 1 | 随发布 | [详情](securities-master.html) |
| [证券简称变更](name-history.html) | `reference/name_history.parquet` | 2010-01-04 .. 2026-09-30 | 9,611 | 1 | 随发布 | [详情](name-history.html) |
| [ST 状态区间](st-history.html) | `reference/st_history.parquet` | 1998-04-28 .. 2026-12-09 | 2,843 | 1 | 随发布 | [详情](st-history.html) |
| [涨跌停价（2011–2026）](price-limits.html) | `reference/price_limits/<YYYY>.parquet` | 2011-01-04 .. 2026-12-10 | 14,371,980 | 16 | 随发布 | [详情](price-limits.html) |
| [股本变更事件（PIT）](share-capital.html) | `reference/share_capital.parquet` | 2008-12-25 .. 2026-09-30 | 394,914 | 1 | 随发布 | [详情](share-capital.html) |
| [每日股本与市值](share-capital-daily.html) | `reference/share_capital_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-10 | 14,173,764 | 16 | 随发布 | [详情](share-capital-daily.html) |
| [北交所旧代码映射](bse-code-map.html) | `reference/bse_code_map.parquet` | —（映射表） | 337 | 1 | 随发布 | [详情](bse-code-map.html) |
| [停牌日表（增量期）](suspensions.html) | `reference/suspensions.parquet` | 2026-10-08 .. 2026-12-04 | 228 | 1 | 随发布 | [详情](suspensions.html) |
| [1m 缺口分类（2026-10 起）](stock-1m-gaps.html) | `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 2026-10-08 .. 2026-12-07 | 492 | 1 | 随发布 | [详情](stock-1m-gaps.html) |
| [申万行业归属 2014 版](sw-member-2014.html) | `reference/sw_member_2014.parquet` | 1990-12-10 .. 2021-12-13 | 6,175 | 1 | 已冻结 | [详情](sw-member-2014.html) |
| [申万行业归属 2021 版](sw-member-2021.html) | `reference/sw_member_2021.parquet` | 1986-12-20 .. 2026-11-12 | 7,766 | 1 | 随发布 | [详情](sw-member-2021.html) |
| [筹码分布（2018–2026）](chip-distribution.html) | `reference/chip_distribution_daily/<YYYY>.parquet` | 2018-01-02 .. 2026-12-11 | 19,433,382 | 18 | 随发布 | [详情](chip-distribution.html) |
| [限售解禁（2010–2034）](share-unlock.html) | `reference/share_unlock_schedule/<YYYY>.parquet` | 2005-08-19 .. 2034-01-20 | 10,745,064 | 50 | 随发布 | [详情](share-unlock.html) |
| [股东增减持](shareholder-trades.html) | `reference/shareholder_trades.parquet` | 2010-01-04 .. 2026-12-10 | 710,516 | 2 | 随发布 | [详情](shareholder-trades.html) |

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
