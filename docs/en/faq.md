<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/faq.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/faq.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](index.html) / FAQ

# Frequently asked questions

Quick answers: free, no registration, updated every trading day; 1-minute and daily bars cover 2011-01-04 to 2026-12-22, 1,360 files and 41.51 GB in total including 15 reference tables and broad indices, and you can download just the part you need; the 1-minute `ts` is the bar END time.

Short answers on downloading, opening and using the data; column detail lives on the dataset pages and verification on the data-quality page.

### I only need daily bars or the last two years. Can I download just that?

Yes, and that is the recommended way. Open the [Quark Drive share](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8), go to `stock/1d/` and tick the years you want; a full year of market-wide daily bars for 2024 is only 23.1 MB. Minute bars live under `stock/1m/<year>/`, split by month, so you can pick single months too.

### What is included in this free China A-share quantitative backtest dataset?

20 datasets (1,360 Parquet files, 41.51 GB) covering 2011-01-04 to 2026-12-22, free with no registration: full-market Shanghai, Shenzhen, and Beijing A-share 1-minute and daily OHLCV bars (delisted stocks included), ex-dividend adjustment factors, 9 broad-market index daily series and 6 index 1-minute series, plus 15 reference tables (securities master, trading calendar, daily price limits, ST/*ST intervals, suspensions, name history, daily market cap & share capital, point-in-time share capital changes, Shenwan 2014 & 2021 industry classifications, chip distribution, share unlock schedules, shareholder trades, BSE legacy code map, and minute-gap classifications), plus free Sep–Nov 2026 Level-2 order-book and tick data. See the [dataset index](datasets/index.html).

### What is Parquet? Can I convert it to Excel / CSV?

Parquet is a compressed table format used across data analysis: much smaller than CSV and faster to read. One line of Python opens it: `pd.read_parquet("2024.parquet")`; add `.to_csv("2024.csv", index=False)` to get a CSV for Excel. DuckDB and Polars read it directly too.

### How do I query large China A-share Parquet folders efficiently with Polars, DuckDB, PyArrow, or pandas?

Every file is kept under 48 MB and sorted by `(symbol, ts)`, ideal for lazy scanning and predicate pushdown: in Polars use `pl.scan_parquet("stock/1m/2024/*.parquet").filter(pl.col("symbol") == "600000.XSHG").collect()` to load only the symbols you need; DuckDB queries folders directly via `SELECT * FROM read_parquet('stock/1d/*.parquet')`, and PyArrow supports `pyarrow.dataset` filtering. Convert `ts` to `Asia/Shanghai` for Beijing Time; runnable examples are on every [dataset page](datasets/index.html).

### Where can I download free A-share 1-minute historical data?

Right here: the [public Quark Drive share](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8) (the link carries passcode `D7f8`), no registration. Minute bars are under `stock/1m/<year>/` and cover 2011-01-04 to 2026-12-22, 3,519,939,281 rows in total.

### Is there free China A-share minute data in Parquet?

Yes. 1-minute and daily bars are both Parquet with the same 8 columns (`ts, symbol, open, high, low, close, volume, amount`), so one loader reads both, and Polars, PyArrow and DuckDB can scan a whole directory at once.

### Is it really free?

Yes. The data is free and public; this site needs no registration and collects no email. The site is static HTML with no analytics or trackers.

### How often is it updated?

Stock 1-minute bars, daily bars and adjustment factors are updated after every trading close; index and reference tables are updated in batches. Each table's latest date is shown in the [dataset index](datasets/index.html).

### How do I check a download is complete, and how is data accuracy verified?

Two layers of verification: first, `manifest.json` at the share root records exact byte size and SHA256 for all 1,360 files so every download can be checked byte for byte (ready-made code is on the [AI agent page](ai-agents.html)); second, an independent tick-level re-aggregation across 110 stocks confirmed a 100% match on daily OHLC and turnover and a 99.97% exact match on 1-minute closes. Full tables are on the [data quality page](quality.html).

### Is the 1-minute `ts` the start or the end of the bar, and how many bars per day?

The end, with 241 bars per trading day. `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`. An independent tick aggregation confirms the rule.

### How are adjusted prices computed?

Adjustment factors are recorded per ex-rights / ex-dividend event. Read every year's file, match each bar to the latest factor at or before its date (a backward asof join by symbol), then compute: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar match, dropped when mapping), mapped to the bar suffixes `.XSHG` / `.XSHE` / `.XBSE` via `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE`; the [adjustment factor page](datasets/adj-factor.html) has complete runnable code.

### Does it include delisted stocks to avoid survivorship bias?

Yes — the universe is survivorship-bias-free across Shanghai, Shenzhen, and Beijing A-shares. `reference/securities_master.parquet` lists all 5,961 A-shares including every delisted company with `list_date`, `delist_date`, board, and delisting reason; paired with `st_history.parquet`, `suspensions.parquet`, and `price_limits/`, backtests reconstruct the exact historical tradable universe. See the [securities master page](datasets/securities-master.html).

### Does the dataset include China broad-market indices like CSI 300, CSI 1000, SSE Composite, and ChiNext?

Yes. It provides 9 broad-market index daily series (SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000, CSI 2000; see [index daily bars](datasets/index-1d.html)) and 6 index 1-minute series (SSE Composite, CSI 300, STAR 50, CSI 1000, SZSE Component, ChiNext; see [index 1-minute bars](datasets/index-1m.html)), using the exact same 8 columns as stock 1-minute bars.

### Are daily price limits (limit-up / limit-down), ST/*ST history, and a trading calendar included?

Yes, all in Parquet: `reference/price_limits/` provides daily limit-up and limit-down prices, rates, and limit-hit flags (see [daily price limits](datasets/price-limits.html)); `reference/st_history.parquet` provides historical ST/*ST intervals with announcement dates (see [ST status intervals](datasets/st-history.html)); and `reference/trade_calendar.parquet` lists all 9,040 open days from 1990-12-19 to 2027-12-31 including previous/next open days and published future holidays (see [trading calendar](datasets/trade-calendar.html)).

### Does it include Shenwan industry classifications (2014 / 2021) and daily market cap, float shares, and turnover?

Yes. Both Shenwan [2014 edition](datasets/sw-member-2014.html) (`sw_member_2014.parquet`) and [2021 edition](datasets/sw-member-2021.html) (`sw_member_2021.parquet`) provide level-1 through level-3 industry codes, names, and membership dates. For size and liquidity factors, [daily share capital and market value](datasets/share-capital-daily.html) gives daily total/float/free-float shares, total/float market cap, and free-float turnover, while [share-capital change events](datasets/share-capital.html) adds point-in-time `ann_date` / `available_date` columns.

### Are chip distribution, restricted share unlock schedules, and shareholder/insider trades included?

Yes: `reference/chip_distribution_daily/` provides daily 5/15/50/85/95 cost percentiles, weighted average cost, and winner rate (see [chip distribution](datasets/chip-distribution.html)); `reference/share_unlock_schedule/` provides holder-level unlock schedules by unlock year including announced future unlocks (see [share unlock schedule](datasets/share-unlock.html)); and `reference/shareholder_trades.parquet` records major shareholder and insider increase/decrease filings (see [shareholder trades](datasets/shareholder-trades.html)). Filter with `ann_date <= t` for point-in-time backtesting.

### Does it cover Beijing Stock Exchange (BSE) stocks and legacy-to-920xxx code mapping?

Yes. Beijing Stock Exchange stocks (`.XBSE`, current `920xxx.XBSE` codes) are included across bars and reference tables; `reference/bse_code_map.parquet` maps 337 legacy codes to current `920xxx` codes with switch dates (see [BSE legacy code map](datasets/bse-code-map.html)), and `pre_bse_cutoff_date` in the securities master cleanly separates the former select-tier phase.

### How are suspension days represented?

Up to 2026-09, a stock suspended all day carries 241 zero-volume flat bars; from 2026-10, suspension days are listed in `reference/suspensions.parquet` and minute-bar gaps are classified in `reference/stock_1m_gaps.parquet`.

### What do the suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?

Shanghai, Shenzhen and Beijing exchanges. Adjustment-factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar match), mapped `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE`, and index file names use `.SH` / `.SZ` / `.CSI`.

### Where can I download A-share Level-2 depth and tick data?

From the [Level-2 share](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV) (the link carries passcode `dZqV`): 59 trading days from September to November 2026 with 10-level snapshots, order submissions and trades; the CSV set includes ETFs and convertible bonds, and November also has a stocks Parquet set. See the [Level-2 page](level2.html).

### How do I automate daily incremental sync, and are there instructions for AI coding agents?

Run the bundled cross-platform script `sync_datahub.py` after each trading close — it downloads only new or updated files and verifies SHA256 automatically. You can also hand the repo URL or [For AI agents](ai-agents.html) to Claude Code, Codex, or OpenCode for one-prompt selective download, verification, and loading.

### Where do I report a data issue?

Open an issue on [GitHub Issues](https://github.com/insogao/a-stock-quark/issues) with the file path, symbol and date.

### I saved the old (v1) link before. What now?

The old directory stopped updating on 2026-12-10. Save the link on this site instead, which is updated every trading day, and keep the two directories separate.

### Is there a free Chinese financial news or filings corpus?

Yes. The [Chinese financial news corpus](news-corpus.html) has 7,318,059 full-text newswire flashes, 4,246,169 filing titles with PDF links, 2,507,093 headlines and 31,769 CCTV news transcripts from 2021 to the present, in Parquet, updated daily. [Download from Quark Drive](https://pan.quark.cn/s/f7df62152196?pwd=9J1X) (the link carries passcode `9J1X`).

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
