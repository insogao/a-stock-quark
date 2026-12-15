<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/faq.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/faq.md
> Data through: 2026-12-14 · Page generated: 2026-12-15 · Data version: v2.20261215.170508

[Home](index.html) / FAQ

# Frequently asked questions

Quick answers: free, no registration, updated every trading day; 1-minute and daily bars cover 2011-01-04 to 2026-12-14, 1,358 files and 41.41 GB in total, and you can download just the part you need; the 1-minute `ts` is the bar END time.

Short answers on downloading, opening and using the data; column detail lives on the dataset pages and verification on the data-quality page.

### I only need daily bars or the last two years. Can I download just that?

Yes, and that is the recommended way. Open the [Quark Drive share](https://pan.quark.cn/s/751796d2385a?pwd=b9dp), go to `stock/1d/` and tick the years you want; a full year of market-wide daily bars for 2024 is only 23.1 MB. Minute bars live under `stock/1m/<year>/`, split by month, so you can pick single months too.

### What is Parquet? Can I convert it to Excel / CSV?

Parquet is a compressed table format used across data analysis: much smaller than CSV and faster to read. One line of Python opens it: `pd.read_parquet("2024.parquet")`; add `.to_csv("2024.csv", index=False)` to get a CSV for Excel. DuckDB and Polars read it directly too.

### Where can I download free A-share 1-minute historical data?

Right here: the [public Quark Drive share](https://pan.quark.cn/s/751796d2385a?pwd=b9dp) (the link carries passcode `b9dp`), no registration. Minute bars are under `stock/1m/<year>/` and cover 2011-01-04 to 2026-12-14, 3,511,871,083 rows in total.

### Is there free China A-share minute data in Parquet?

Yes. 1-minute and daily bars are both Parquet with the same 8 columns (`ts, symbol, open, high, low, close, volume, amount`), so one loader reads both, and Polars, PyArrow and DuckDB can scan a whole directory at once.

### Is it really free?

Yes. The data is free and public; this site needs no registration and collects no email. The site is static HTML with no analytics or trackers.

### How often is it updated?

Stock 1-minute bars, daily bars and adjustment factors are updated after every trading close; index and reference tables are updated in batches. Each table's latest date is shown in the [dataset index](datasets/index.html).

### How do I check a download is complete?

`manifest.json` at the share root is the file manifest, with size and SHA256 for every file. Compare the size, then the SHA256; the [AI agent instructions](ai-agents.html) include ready-made verification code.

### Is the 1-minute `ts` the start or the end of the bar?

The end. `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. An independent tick aggregation confirms the rule.

### How are adjusted prices computed?

Adjustment factors are recorded per ex-rights / ex-dividend event. Read every year's file, match each bar to the latest factor at or before its date (a backward asof join by symbol), then compute: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Factor files use `.SH` / `.SZ` / `.BJ`, which map one-to-one to the bar suffixes `.XSHG` / `.XSHE` / `.XBSE`; the [adjustment factor page](datasets/adj-factor.html) has complete runnable code.

### Does it include delisted stocks?

Yes. The securities master lists 5,957 A-shares including delisted names; `list_date` / `delist_date` give each stock's lifespan.

### How are suspension days represented?

Up to 2026-09, a stock suspended all day carries 241 zero-volume flat bars; from 2026-10, suspension days are listed in `reference/suspensions.parquet` and minute-bar gaps are classified in `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`.

### What do the suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?

Shanghai, Shenzhen and Beijing exchanges. Adjustment-factor files use `.SH` / `.SZ` / `.BJ` (mapping `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE`), and index file names use `.SH` / `.SZ` / `.CSI`.

### Where can I download A-share Level-2 depth and tick data?

From the [Level-2 share](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV) (the link carries passcode `dZqV`): 59 trading days from September to November 2026 with 10-level snapshots, order submissions and trades; the CSV set includes ETFs and convertible bonds, and November also has a stocks Parquet set. See the [Level-2 page](level2.html).

### Are there instructions for AI agents?

Yes. [For AI agents](ai-agents.html) is a step-by-step guide: set up, choose the scope, download and verify with SHA256, plus pandas / pyarrow loading code.

### Where do I report a data issue?

Open an issue on [GitHub Issues](https://github.com/insogao/a-stock-quark/issues) with the file path, symbol and date.

### I saved the old (v1) link before. What now?

The old directory stopped updating on 2026-12-10. Save the link on this site instead, which is updated every trading day, and keep the two directories separate.

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
