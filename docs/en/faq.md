<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/faq.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/faq.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../en/index.html) / FAQ

# Frequently asked questions

Quick answers: the A-share data is free, public and updated every trading day; 1-minute and daily bars cover 2011-01-04 to 2026-12-10, 1,275 files and 41.17 GB in total; download it from the v2 public share on Quark Drive (passcode b9dp); the 1-minute `ts` is the bar END time.

Short answers on downloading, conventions and usage; the dataset pages and the data-quality page carry the detail.

### Where can I download free A-share 1-minute historical data?

`b9dp`

`stock/1m/<YYYY>/`

### Is there free China A-share minute data in Parquet format?

`stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet`

`ts, symbol, open, high, low, close, volume, amount`

### Is the data completely free?

### Can I use it commercially?

`LICENSE`

### How often is the A-share data updated?

`manifest.json`

### How do I verify a download?

`manifest.json`

`files[].size`

`sha256`

`sealed`

`open`

### Is the 1-minute `ts` the start or the end of the bar?

`09:30`

`09:31`

`15:00`

### How are adjusted prices computed?

`(symbol, date)`

`adj_factor`

### Does it include delisted stocks?

`list_date`

`delist_date`

### Why are some suspended days missing bars?

`reference/suspensions.parquet`

`reference/stock_1m_gaps_2026-10_to_2026-12.parquet`

### What do the symbol suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?

`.SH`

`.SZ`

`.CSI`

### What is the difference between v1 and v2?

### Can I still use data from 2026-10-01 onward?

`ts < 2026-10-01`

### Where can I download A-share Level-2 tick data?

`dZqV`

### Are there instructions for AI agents?

`ai-agents.html`

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
