<!-- markdown twin of https://insogao.github.io/a-stock-quark/faq.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/faq.md
> 数据更新至: 2026-12-23 · 页面生成于: 2026-12-24 · 数据版本: v2.20261224.103225

[首页](index.html) / 常见问题

# 常见问题

速答：免费、无需注册、每个交易日更新；1 分钟线与日线覆盖 2011-01-04 至 2026-12-23，共 1,361 个文件 / 41.52 GB，含 15 张参考表与宽基指数，可以只下需要的部分；1 分钟 `ts` 是 K 线结束时刻。

下载、打开和使用的短答案；字段细节在各数据集页，校验结果在数据质量页。

### 只想要日线或最近两年的数据，可以只下一部分吗？

可以，而且推荐这样做。打开[夸克网盘分享](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)，进入 `stock/1d/` 勾选需要的年份即可，例如 2024 年全市场日线只有 23.1 MB。分钟线在 `stock/1m/<年份>/` 下按月拆分，同样可以只挑几个月。

### 这份免费 A 股量化数据集一共包含哪些数据？

共 20 个数据集（1,361 个 Parquet 文件、41.52 GB），覆盖 2011-01-04 至 2026-12-23，免费下载、无需注册：沪深北全市场（含退市）股票 1 分钟 K 线与日线、复权因子、9 个宽基指数日线与 6 个宽基指数 1 分钟线，以及 15 张参考表（证券主表、交易日历、涨跌停价、ST 区间、停牌、简称变更、每日股本与市值、按公告时点股本变更、申万行业 2014/2021、筹码分布、限售解禁、股东增减持、北交所代码映射与分钟线缺口分类）；另附 2026 年 9–11 月 Level-2 十档与逐笔数据。详见[数据集总览](datasets/index.html)。

### Parquet 是什么？能转成 Excel / CSV 吗？

Parquet 是数据分析常用的压缩表格格式，比 CSV 小得多、读得更快。Python 一行就能打开：`pd.read_parquet("2024.parquet")`；想用 Excel 看，再加一行 `.to_csv("2024.csv", index=False)` 即可。DuckDB、Polars 也能直接读。

### 怎么用 Polars、DuckDB、PyArrow 或 pandas 高效读取几十 GB 的 A 股 Parquet 行情？

所有文件均控制在 48 MB 以内且按 `(symbol, ts)` 排序，推荐按需惰性扫描：`pl.scan_parquet("stock/1m/2024/*.parquet").filter(pl.col("symbol") == "600000.XSHG").collect()`，只把目标股票读进内存；DuckDB 可直接 `SELECT * FROM read_parquet('stock/1d/*.parquet')`，PyArrow 支持 `pyarrow.dataset` 过滤下推。时间戳 `ts` 用 `Asia/Shanghai` 转换即得北京时间，各[数据集详情页](datasets/index.html)都附有可直接运行的读取代码。

### 哪里可以免费下载 A 股 1 分钟历史数据？

就在这里：[夸克网盘公开分享](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)（链接已含提取码 `D7f8`，点开自动填入），无需注册。1 分钟线放在 `stock/1m/<年份>/`，覆盖 2011-01-04 至 2026-12-23，共 3,521,282,856 行。

### 有 Parquet 格式的 A 股分钟线吗？

有。1 分钟线和日线都是 Parquet，表格列完全一致（共 8 列：`ts, symbol, open, high, low, close, volume, amount`），同一段代码可以直接读取，Polars、PyArrow、DuckDB 都能一次扫描整个目录。

### 真的完全免费吗？

是。数据免费公开，本站无需注册、不收集邮箱。网站是纯静态页面，没有分析脚本和跟踪器。

### 多久更新一次？

股票 1 分钟线、日线与复权因子每个交易日收盘后更新；指数与参考表批量更新。每张表的最新日期写在[数据集总览](datasets/index.html)里。

### 下载后怎么确认文件完整？数据准确度有没有验证过？

两重验证：第一，网盘根目录的 `manifest.json` 登记了全部 1,361 个文件的大小和 SHA256，下载后先比大小、再比 SHA256 即可确认完整无损（[给 AI 助手的说明](ai-agents.html)提供现成校验脚本）；第二，抽样 110 只股票用独立逐笔数据重新聚合后逐值比对，日线开高低收与成交额 100% 一致，1 分钟收盘价 99.97% 完全相同。完整核对表见[数据质量页](quality.html)。

### 1 分钟 K 线的 `ts` 是开始还是结束时刻？每天多少根？

结束时刻，每个交易日 241 根。`09:30` 是开盘集合竞价那根，`09:31` 那根覆盖 09:30:00–09:30:59，依此类推到 `15:00`。这一口径已用独立逐笔数据核对。

### 复权价怎么算？

复权因子按除权除息事件记录，读取全部年份后，按股票和日期向前匹配最近一次除权记录（backward asof），再计算：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。因子文件的代码后缀是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，无行情对应，映射时丢弃），用 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE` 映射到行情的 `.XSHG` / `.XSHE` / `.XBSE`；[复权因子页](datasets/adj-factor.html)有可直接运行的完整代码。

### 包含退市股票吗？回测能避免幸存者偏差吗？

包含，可完整避开幸存者偏差。证券主表 `reference/securities_master.parquet` 收录沪深北全市场 5,962 只 A 股（含所有已退市公司），给出 `list_date` / `delist_date`、板块和退市原因；配合 `st_history.parquet`、`suspensions.parquet` 与 `price_limits/`，回测股票池能精确还原每个历史交易日真实可交易的全市场。详见[证券主表页](datasets/securities-master.html)。

### 包含沪深 300、中证 1000、上证指数、创业板指等宽基指数历史数据吗？

包含。提供 9 个宽基指数日线（上证指数、沪深 300、科创 50、中证 1000、中证 500、深证成指、创业板指、国证 2000、中证 2000，见[指数日线页](datasets/index-1d.html)）和 6 个宽基指数 1 分钟线（上证指数、沪深 300、科创 50、中证 1000、深证成指、创业板指，见[指数 1 分钟线页](datasets/index-1m.html)），指数分钟线与个股分钟线采用同一套 8 列结构。

### 有没有 A 股历史涨跌停价、ST / *ST 区间和交易日历？

都有，全部为 Parquet 格式：`reference/price_limits/` 提供逐日涨停价、跌停价、比例及封板标记（见[涨跌停价页](datasets/price-limits.html)）；`reference/st_history.parquet` 提供历年 ST / *ST 区间与公告日（见[ST 状态区间页](datasets/st-history.html)）；`reference/trade_calendar.parquet` 覆盖 1990-12-19 至 2027-12-31 共 9,040 个开市日，含前后开市日及未来休市安排（见[交易日历页](datasets/trade-calendar.html)）。

### 包含申万行业分类（2014 / 2021 版）和每日总市值、流通市值、换手率数据吗？

包含。申万行业同时提供[2014 版](datasets/sw-member-2014.html)（`sw_member_2014.parquet`）与[2021 版](datasets/sw-member-2021.html)（`sw_member_2021.parquet`）一至三级行业及纳入/移出日期；市值与股本提供按年拆分的[每日股本与市值](datasets/share-capital-daily.html)（总股本、流通股本、自由流通股本、总市值、流通市值、自由流通换手率），以及带 `ann_date` / `available_date` 的[按公告时点股本变更表](datasets/share-capital.html)（回测防未来函数）。

### 有筹码分布、限售解禁时间表和股东增减持数据吗？

都有：`reference/chip_distribution_daily/` 提供逐日 5/15/50/85/95 分位成本、加权平均成本与获利比例（见[筹码分布页](datasets/chip-distribution.html)）；`reference/share_unlock_schedule/` 提供按解禁日分年的持有人明细，含已公告的未来解禁计划（见[限售解禁页](datasets/share-unlock.html)）；`reference/shareholder_trades.parquet` 提供大股东与高管增减持公告明细（见[股东增减持页](datasets/shareholder-trades.html)）。带 `ann_date` 的表用 `ann_date <= t` 即可防未来函数。

### 支持北交所（BSE）股票以及旧代码（83/87）到 920 新代码的映射吗？

完整支持。行情与参考表全部包含北交所股票（后缀 `.XBSE`，现行代码 `920xxx.XBSE`）；`reference/bse_code_map.parquet` 提供 337 对旧代码到 `920xxx` 的对照与切换日（见[北交所旧代码映射页](datasets/bse-code-map.html)），证券主表的 `pre_bse_cutoff_date` 可清晰区分原精选层阶段与北交所阶段。

### 停牌日怎么识别？

2026-09 及以前，全天停牌的股票以 241 根零成交平盘 K 线表示；2026-10 起，停牌日记录在 `reference/suspensions.parquet`，分钟线缺口的分类记录在 `reference/stock_1m_gaps.parquet`。

### 股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE` 是什么？

分别是上交所、深交所、北交所。复权因子文件用 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，无行情对应），映射关系 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE`；指数文件名用 `.SH` / `.SZ` / `.CSI`。

### A 股 Level-2 十档与逐笔数据在哪里下载？

[Level-2 数据分享](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV)（链接已含提取码 `dZqV`）：2026 年 9–11 月共 59 个交易日，十档快照、逐笔委托与逐笔成交，CSV 版含 ETF 与可转债，11 月另有股票 Parquet 版。详见 [Level-2 页面](level2.html)。

### 怎么每天自动增量同步？有给 Claude Code 等 AI 助手的下载说明吗？

有。仓库自带跨平台增量同步脚本 `sync_datahub.py`，每个交易日重跑同一条命令，只下载新增和更新的文件并自动校验 SHA256。把仓库链接或[给 AI 助手](ai-agents.html)发给 Claude Code / Codex / OpenCode 等本地 AI 助手，一句话就能完成按需同步与校验。

### 发现数据问题去哪里反馈？

请在 [GitHub Issues](https://github.com/insogao/a-stock-quark/issues) 提交，写清文件路径、股票代码和日期。

### 以前保存过旧版（v1）链接怎么办？

旧版目录已在 2026-12-10 停止更新。请改用本站的链接重新保存，新版每个交易日更新；不要把新旧两套目录混在一起使用。

### 有免费的 A 股财经新闻或公告语料库吗？

有。[A 股财经新闻语料库](news-corpus.html)收录 2021 年至今的 7,323,403 条财经快讯（含正文）、4,247,619 条公告标题与 PDF 链接、2,509,667 条新闻标题和 31,793 条新闻联播文字稿，Parquet 格式，每日更新。[夸克网盘直接下载](https://pan.quark.cn/s/f7df62152196?pwd=9J1X)（链接已含提取码 `9J1X`）。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

---

机器可读文件: [catalog.json](catalog.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)
