<!-- markdown twin of https://insogao.github.io/a-stock-quark/faq.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/faq.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-15 · 数据版本: v2.20261215.170508

[首页](index.html) / 常见问题

# 常见问题

速答：免费、无需注册、每个交易日更新；1 分钟线与日线覆盖 2011-01-04 至 2026-12-14，共 1,358 个文件 / 41.41 GB，可以只下需要的部分；1 分钟 `ts` 是 K 线结束时刻。

下载、打开和使用的短答案；字段细节在各数据集页，校验结果在数据质量页。

### 只想要日线或最近两年的数据，可以只下一部分吗？

可以，而且推荐这样做。打开[夸克网盘分享](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)，进入 `stock/1d/` 勾选需要的年份即可，例如 2024 年全市场日线只有 23.1 MB。分钟线在 `stock/1m/<年份>/` 下按月拆分，同样可以只挑几个月。

### Parquet 是什么？能转成 Excel / CSV 吗？

Parquet 是数据分析常用的压缩表格格式，比 CSV 小得多、读得更快。Python 一行就能打开：`pd.read_parquet("2024.parquet")`；想用 Excel 看，再加一行 `.to_csv("2024.csv", index=False)` 即可。DuckDB、Polars 也能直接读。

### 哪里可以免费下载 A 股 1 分钟历史数据？

就在这里：[夸克网盘公开分享](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)（链接已含提取码 `b9dp`，点开自动填入），无需注册。1 分钟线放在 `stock/1m/<年份>/`，覆盖 2011-01-04 至 2026-12-14，共 3,511,871,083 行。

### 有 Parquet 格式的 A 股分钟线吗？

有。1 分钟线和日线都是 Parquet，表格列完全一致（共 8 列：`ts, symbol, open, high, low, close, volume, amount`），同一段代码可以直接读取，Polars、PyArrow、DuckDB 都能一次扫描整个目录。

### 真的完全免费吗？

是。数据免费公开，本站无需注册、不收集邮箱。网站是纯静态页面，没有分析脚本和跟踪器。

### 多久更新一次？

股票 1 分钟线、日线与复权因子每个交易日收盘后更新；指数与参考表批量更新。每张表的最新日期写在[数据集总览](datasets/index.html)里。

### 下载后怎么确认文件完整？

网盘根目录的 `manifest.json` 是文件清单，记录每个文件的大小和 SHA256。先比大小，再算 SHA256 对照即可；[给 AI 助手的说明](ai-agents.html)里有现成的校验代码。

### 1 分钟 K 线的 `ts` 是开始还是结束时刻？

结束时刻。`09:30` 是开盘集合竞价那根，`09:31` 那根覆盖 09:30:00–09:30:59，依此类推到 `15:00`，全天 241 根。这一口径已用独立逐笔数据核对。

### 复权价怎么算？

复权因子按除权除息事件记录，读取全部年份后，按股票和日期向前匹配最近一次除权记录（backward asof），再计算：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。因子文件的代码后缀是 `.SH` / `.SZ` / `.BJ`，与行情的 `.XSHG` / `.XSHE` / `.XBSE` 一一对应，[复权因子页](datasets/adj-factor.html)有可直接运行的完整代码。

### 包含退市股票吗？

包含。证券主表收录 5,957 只 A 股，含已退市公司，用 `list_date` / `delist_date` 即可确定每只股票的存续区间。

### 停牌日怎么识别？

2026-09 及以前，全天停牌的股票以 241 根零成交平盘 K 线表示；2026-10 起，停牌日记录在 `reference/suspensions.parquet`，分钟线缺口的分类记录在 `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`。

### 股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE` 是什么？

分别是上交所、深交所、北交所。复权因子文件用 `.SH` / `.SZ` / `.BJ`（对应关系 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE`），指数文件名用 `.SH` / `.SZ` / `.CSI`。

### A 股 Level-2 十档与逐笔数据在哪里下载？

[Level-2 数据分享](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV)（链接已含提取码 `dZqV`）：2026 年 9–11 月共 59 个交易日，十档快照、逐笔委托与逐笔成交，CSV 版含 ETF 与可转债，11 月另有股票 Parquet 版。详见 [Level-2 页面](level2.html)。

### 有给 AI 助手的下载说明吗？

有。[给 AI 助手](ai-agents.html)是一份可以直接执行的步骤：准备环境、选好范围、下载并用 SHA256 校验，另附 pandas / pyarrow 读取代码。

### 发现数据问题去哪里反馈？

请在 [GitHub Issues](https://github.com/insogao/a-stock-quark/issues) 提交，写清文件路径、股票代码和日期。

### 以前保存过旧版（v1）链接怎么办？

旧版目录已在 2026-12-10 停止更新。请改用本站的链接重新保存，新版每个交易日更新；不要把新旧两套目录混在一起使用。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

链接已含提取码 b9dp，点开自动填入

---

机器可读文件: [catalog.json](catalog.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)
