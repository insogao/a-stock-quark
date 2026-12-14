<!-- markdown twin of https://insogao.github.io/a-stock-quark/faq.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/faq.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](index.html) / 常见问题

# 常见问题

速答：这份 A 股数据免费、公开、每个交易日更新；1 分钟线与日线覆盖 2011-01-04 至 2026-12-10，全树 1,275 个文件 / 41.17 GB；下载在夸克网盘 v2 分享（提取码 b9dp）；1 分钟 `ts` 是 bar 结束时刻。

关于下载、字段口径和使用方式的短答案；细节在数据集页与数据质量页。

### 哪里可以免费下载 A 股 1 分钟历史数据？

`b9dp`

`stock/1m/<YYYY>/`

### 有 A 股分钟线的 Parquet 数据吗？

`stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet`

`ts, symbol, open, high, low, close, volume, amount`

### 这份 A 股数据完全免费吗？

### 可以用于商业用途吗？

`LICENSE`

### A 股数据多久更新一次？

`manifest.json`

### 下载后怎么校验文件是否完整？

`manifest.json`

`files[].size`

`sha256`

`sealed`

`open`

### 1 分钟 bar 的 `ts` 是开始还是结束时间？

`09:30`

`09:31`

`15:00`

### 复权价怎么算？

`(symbol, date)`

`adj_factor`

### 包含退市股票吗？

`list_date`

`delist_date`

### 为什么有些停牌日没有 K 线？

`reference/suspensions.parquet`

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet`

### 股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE` 是什么？

`.SH`

`.SZ`

`.CSI`

### v1 和 v2 两份数据有什么区别？

### 2026-10-01 之后的留出期数据还能用吗？

`ts < 2026-10-01`

### A 股 Level-2 逐笔数据在哪里下载？

`dZqV`

### 有没有给 AI 助手的下载说明？

`ai-agents.html`

---

机器可读文件: [catalog.json](catalog.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)
