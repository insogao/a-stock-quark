<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/ -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/index.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

Free · no registration · updated every trading day · latest 2026-12-31

# Every China A-share, 1-minute and daily bars since 2011, free to download

1-minute bars, daily bars, adjustment factors, broad indices and 15 reference tables for all 5,965 Shanghai, Shenzhen and Beijing A-shares, delisted names included. A complete 241 bars per day since 2011, all in Parquet, updated after every trading close, with a SHA256 for every file.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8) [Browse all 27 datasets](datasets/index.html)

The link already carries passcode D7f8 · no registration on this site · split by year and month, take only what you need

[github.com/insogao/a-stock-quark](https://github.com/insogao/a-stock-quark) Useful? A star helps others find it.

- **Date span**: 2011–2026 — 2011-01-04 to 2026-12-31
- **Stocks**: 5,965 — whole market, delisted included
- **Total size**: 44.77 GB — 1,734 files, each under 48 MB
- **Total rows**: 4.01 bn — 4,014,899,464 rows
- **Datasets**: 27 — 7 quote / index sets + 5 fundamental + 15 reference tables
- **Updates**: Every trading day — new data appended after the close

## Why this dataset

- **The whole market, delisted names included.** 5,965 A-shares with listing and delisting dates, ST intervals, suspensions and price limits, so a backtest universe avoids survivorship bias.
- **Complete 1-minute history.** Since 2011, 241 bars every trading day, from the `09:30` opening call-auction bar to the `15:00` closing bar.
- **Per-file verification.** The file manifest `manifest.json` lists size, rows, date range and SHA256 for every file, so each download can be checked byte for byte.
- **Matches an independent source.** For 110 stocks, independently aggregated tick data was compared value by value: daily open/high/low/close match 100% and 1-minute closes match 99.97% exactly.
- **Updated every trading day.** New data is appended after each close; archived history files never change, so a daily sync only fetches the few files that moved.
- **Download only what you need.** Every file is under 48 MB (largest 48.0 MB), split by year and month, so you can pick exactly the slice you want.

## Open it with 3 lines of Python (one daily file is enough)

No need to download everything first: open `stock/1d/` on the share, download only `2024.parquet` (23.1 MB, a full year of daily bars for the whole market), put it next to your script, run `pip install pandas pyarrow`, then:

```python
import pandas as pd

df = pd.read_parquet("2024.parquet")
print(df[df["symbol"] == "600000.XSHG"].head())
```

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## What is inside

- **1-minute bars** — 3,529,346,234 rows — since 2011, 241 bars a day, split by month
- **Daily bars** — 14,455,642 rows — one file per year, same 8 columns as the minute bars
- **Adjustment factors** — 58,558 ex-date records — for forward and backward adjusted prices
- **Broad indices** — 9 daily · 6 1-minute — SSE Composite, CSI 300, CSI 500, CSI 1000, STAR 50, ChiNext
- **Fundamentals** — 5 tables — statements, daily PE/PB/PS, guidance, preliminary earnings, dividends, point-in-time
- **Reference tables** — 15 tables / 77 files — master, calendar, limits, ST, capital, industry, chips, unlocks, trades
- **Level-2 order book & ticks** — Sep–Nov 2026 — 10-level snapshots, orders & ticks (CSV incl. ETF & convertible bonds)
- **Financial news corpus** — 14.1 M records — newswires, filings, headlines, CCTV news since 2021

File counts, row counts and date ranges on these pages are generated from the file manifest and match the data on the share.

[View the Level-2 depth and tick data (3 months, free)](level2.html) [View the Chinese financial news corpus (free)](news-corpus.html) [See the verification method and results](quality.html) [FAQ](faq.html)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
