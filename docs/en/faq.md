<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/faq.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/faq.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../en/index.html) / FAQ

# Frequently asked questions

Quick answers: the A-share data is free, public and updated every trading day; 1-minute and daily bars cover 2011-01-04 to 2026-12-10, 1,275 files and 41.17 GB in total; download it from the v2 public share on Quark Drive (passcode b9dp); the 1-minute `ts` is the bar END time.

Short answers on downloading, conventions and usage; the dataset pages and the data-quality page carry the detail.

### Where can I download free A-share 1-minute historical data?

From the v2 public share on Quark Drive: https://pan.quark.cn/s/751796d2385a, passcode `b9dp`, no account needed. Minute bars are split by month under `stock/1m/<YYYY>/` and cover 2011-01-04 to 2026-12-10, 3,509,183,692 rows in total.

### Is there free China A-share minute data in Parquet format?

Yes. `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` is Parquet, and 1-minute and daily bars share one 8-column schema (`ts, symbol, open, high, low, close, volume, amount`), so Polars, PyArrow and DuckDB can scan the directory directly.

### Is the data completely free?

Yes. It is shared through a public drive link with no account, payment or email required. The site is static HTML with no analytics, external fonts or trackers.

### Can I use it commercially?

The data is provided for free research use, and the repository does not yet carry a formal licence (`LICENSE` is TBD). Confirm the permitted scope before commercial use, redistribution or building a paid service on it.

### How often is the A-share data updated?

After each trading close, around 17:00 CST. No rows are added on non-trading days; the version and date are recorded in `manifest.json` at the share root and in the repository status file.

### How do I verify a download?

Read `manifest.json` at the share root, compare `files[].size`, then compute `sha256`. `sealed` files should never change; `open` files may still be appended that day. If a check fails, retry after a minute or two instead of overwriting immediately.

### Is the 1-minute `ts` the start or the end of the bar?

The end. `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. An independent tick aggregation confirmed the rule.

### How are adjusted prices computed?

Adjustment factors are a change-event table, not a daily one. Align by backward asof on `(symbol, date)` and carry forward, then compute: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Adjustment applies to prices only, not volume or amount.

### Does it include delisted stocks?

Yes. The securities master lists 5,957 securities including delisted names. Use `list_date` / `delist_date` to define each lifespan rather than inferring from the first and last bar.

### Why are some suspended days missing bars?

From 2011 to 2026-09, fully suspended stocks are filled with 241 zero-volume flat bars. From 2026-10 that fill stops; suspensions are in `reference/suspensions.parquet` and gap categories in `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`.

### What do the symbol suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?

Shanghai, Shenzhen and Beijing exchanges respectively. There are two exceptions: `stock/adj_factor/` keeps the legacy `.SH` / `.SZ` / `.BJ` / `.NQ` suffixes (e.g. `600000.SH`) - map `.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE` and drop `.NQ` (no v2 counterpart) before aligning; and index daily/minute file names use `.SH` / `.SZ` / `.CSI`.

### What is the difference between v1 and v2?

v2 has been the only updated tree since 2026-12-15: minute bars split by month, daily bars and adjustment factors by year. The v1 link still downloads but is frozen at 2026-12-10. The same trading day should match value for value across both trees; report any mismatch instead of merging them.

### Can I still use data from 2026-10-01 onward?

You can download it, but it is sealed holdout: use it only for evaluation, not for training, tuning or feature selection. Slice with `ts < 2026-10-01` when loading for modelling and open it only for evaluation.

### Where can I download A-share Level-2 tick data?

From the separate trial share: https://pan.quark.cn/s/fb9b51845360, passcode `dZqV`. It covers 2026-09 to 2026-11 (59 trading days) with 10-level snapshots, order submissions and trades; the CSV package includes ETFs and convertible bonds, and a stocks-only Parquet rebuild is available for 2026-11. Prices are x10000 integers and volume is in shares.

### Are there instructions for AI agents?

Yes. `ai-agents.html` is a step-by-step, copy-pasteable guide: install the official drive skill, log in by QR code, save the share, download from the manifest and verify SHA256, plus which files to fetch for common tasks and pandas / pyarrow loading code.

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
