<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/ -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/index.md
> 数据更新至: 2026-12-31 · 页面生成于: 2027-01-02 · 数据版本: v2.20270102.190320

[首页](../index.html) / 数据集

# 数据集

共 27 个数据集：7 套行情 / 指数数据、5 张基本面表与 15 张参考表，合计 1,734 个文件、44.77 GB；1 分钟线与日线覆盖 2011-01-04 至 2026-12-31，免费下载，无需注册。

股票 1 分钟线、日线与复权因子每个交易日收盘后更新；指数与参考表批量更新，各表最新日期见下表。每个数据集页都有字段说明、分年覆盖和可直接运行的读取代码。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 包含哪些数据

沪深北全市场 A 股（含已退市）的 1 分钟 K 线、日线与复权因子；9 个宽基指数日线与 6 个宽基指数 1 分钟线；证券主表、交易日历、涨跌停价、ST 区间、停牌、股本与市值、申万行业、筹码分布、限售解禁、股东增减持等 15 张参考表；另有 2026 年 9–11 月 Level-2 十档与逐笔数据（含 ETF 与可转债）。

筛选数据集（名称、路径、关键字）

| 数据集 | 路径 | 时间范围 | 行数 | 文件数 | 更新频率 | 详情 |
| --- | --- | --- | --- | --- | --- | --- |
| [A 股 1 分钟 K 线（2011–2026）](stock-1m.html) | `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2011-01-04 .. 2026-12-31 | 3,529,346,234 | 1,164 | 每交易日更新 | [详情](stock-1m.html) |
| [A 股日线（2011–2026）](stock-1d.html) | `stock/1d/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | 每交易日更新 | [详情](stock-1d.html) |
| [复权因子（除权除息事件）](adj-factor.html) | `stock/adj_factor/<YYYY>.parquet` | 1900-01-01 .. 2026-12-31 | 58,558 | 16 | 每交易日更新（有除权除息时新增记录） | [详情](adj-factor.html) |
| [开盘集合竞价（2025–2026）](auction-open.html) | `stock/auction_open/<YYYY>.parquet` | 2025-01-16 .. 2026-12-31 | 2,595,505 | 2 | 每交易日更新 | [详情](auction-open.html) |
| [ETF 1 分钟 K 线（2015–2026）](etf-1m.html) | `etf/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2015-01-05 .. 2026-12-31 | 403,726,698 | 234 | 每交易日更新 | [详情](etf-1m.html) |
| [宽基指数日线（9 个指数）](index-1d.html) | `index/1d/<code>.parquet` | 2005-01-04 .. 2026-12-31 | 39,482 | 9 | 批量更新 | [详情](index-1d.html) |
| [宽基指数 1 分钟线（6 个指数）](index-1m.html) | `index/1m/<code>/<YYYY>.parquet` | 2011-01-04 .. 2026-11-30 | 4,766,016 | 82 | 批量更新 | [详情](index-1m.html) |
| [财务报表与指标（按可用日）](financials.html) | `fundamental/financials_pit/<YYYY>.parquet` | 1995-07-05 .. 2026-12-16 | 354,825 | 33 | 每个交易日更新 | [详情](financials.html) |
| [每日估值 PE / PB / PS（2011–2026）](valuation-daily.html) | `fundamental/valuation_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | 每个交易日更新 | [详情](valuation-daily.html) |
| [业绩预告](earnings-forecast.html) | `fundamental/earnings_forecast/<YYYY>.parquet` | 2002-04-16 .. 2026-12-31 | 125,775 | 26 | 每个交易日更新 | [详情](earnings-forecast.html) |
| [业绩快报](earnings-express.html) | `fundamental/earnings_express/<YYYY>.parquet` | 2005-04-19 .. 2026-11-06 | 28,588 | 22 | 每个交易日更新 | [详情](earnings-express.html) |
| [分红送转](dividends.html) | `fundamental/dividends/<YYYY>.parquet` | 1991-02-26 .. 2027-01-01 | 272,207 | 37 | 每个交易日更新 | [详情](dividends.html) |
| [交易日历（1990–2027）](trade-calendar.html) | `reference/trade_calendar.parquet` | 1990-12-19 .. 2027-12-31 | 9,040 | 1 | 批量更新 | [详情](trade-calendar.html) |
| [证券主表（含退市）](securities-master.html) | `reference/securities_master.parquet` | 1990-12-10 .. 2026-12-08 | 5,965 | 1 | 批量更新 | [详情](securities-master.html) |
| [证券简称变更](name-history.html) | `reference/name_history.parquet` | 2010-01-04 .. 2026-09-30 | 9,611 | 1 | 批量更新 | [详情](name-history.html) |
| [ST 状态区间](st-history.html) | `reference/st_history.parquet` | 1998-04-28 .. 2026-12-24 | 2,847 | 1 | 批量更新 | [详情](st-history.html) |
| [涨跌停价（2011–2026）](price-limits.html) | `reference/price_limits/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | 批量更新 | [详情](price-limits.html) |
| [股本变更事件（按公告时点取数）](share-capital.html) | `reference/share_capital.parquet` | 2008-12-25 .. 2026-09-30 | 394,914 | 1 | 批量更新 | [详情](share-capital.html) |
| [每日股本与市值](share-capital-daily.html) | `reference/share_capital_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,257,413 | 16 | 批量更新 | [详情](share-capital-daily.html) |
| [北交所旧代码映射](bse-code-map.html) | `reference/bse_code_map.parquet` | —（映射表） | 337 | 1 | 批量更新 | [详情](bse-code-map.html) |
| [停牌日表（2026-10 起）](suspensions.html) | `reference/suspensions.parquet` | 2026-10-08 .. 2026-12-31 | 441 | 1 | 批量更新 | [详情](suspensions.html) |
| [1 分钟线缺口分类（2026-10 起）](stock-1m-gaps.html) | `reference/stock_1m_gaps.parquet` | 2026-10-08 .. 2026-12-07 | 492 | 1 | 批量更新 | [详情](stock-1m-gaps.html) |
| [申万行业归属 2014 版](sw-member-2014.html) | `reference/sw_member_2014.parquet` | 1990-12-10 .. 2021-12-13 | 6,175 | 1 | 历史版本（2021-12 起由 2021 版接替） | [详情](sw-member-2014.html) |
| [申万行业归属 2021 版](sw-member-2021.html) | `reference/sw_member_2021.parquet` | 1986-12-20 .. 2026-11-12 | 7,766 | 1 | 批量更新 | [详情](sw-member-2021.html) |
| [筹码分布（2018–2026）](chip-distribution.html) | `reference/chip_distribution_daily/<YYYY>.parquet` | 2018-01-02 .. 2026-12-31 | 9,794,684 | 9 | 批量更新 | [详情](chip-distribution.html) |
| [限售解禁（2010–2034）](share-unlock.html) | `reference/share_unlock_schedule/<YYYY>.parquet` | 2010-01-04 .. 2034-01-20 | 5,372,532 | 25 | 批量更新 | [详情](share-unlock.html) |
| [股东增减持](shareholder-trades.html) | `reference/shareholder_trades.parquet` | 2010-01-04 .. 2027-01-01 | 356,433 | 1 | 批量更新 | [详情](shareholder-trades.html) |

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
