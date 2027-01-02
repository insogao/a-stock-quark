<div align="center">

[简体中文](README.md) | **English** | [Data Portal](https://insogao.github.io/a-stock-quark/en/)

# a-stock-quark · Free Full-Market China A-Share Quant & High-Frequency Dataset

**2011–Present · SSE, SZSE & BSE (Incl. Delisted) · 1-Min (241 Bars/Day) & Daily OHLCV + Broad Indices · Bonus Level-2 Tick & 10-Level Order Book (CSV incl. ETF & Convertible Bonds) · Offline Parquet · No Registration / API Key · Updated Daily**

<p>
  <a href="https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8"><img src="https://img.shields.io/badge/Free_Download-Quark_Drive_Direct-0052FF?style=for-the-badge" alt="Free Download on Quark Drive"></a>
  <a href="https://insogao.github.io/a-stock-quark/en/"><img src="https://img.shields.io/badge/Data_Portal-Schemas_%26_Coverage-0E8A16?style=for-the-badge" alt="English Data Portal"></a>
  <a href="https://github.com/insogao/a-stock-quark/stargazers"><img src="https://img.shields.io/github/stars/insogao/a-stock-quark?style=for-the-badge&color=F59E0B" alt="GitHub Stars"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Universe-SSE_·_SZSE_·_BSE_·_Incl._Delisted-2ea44f" alt="Full Market Including Delisted">
  <img src="https://img.shields.io/badge/1m_Bars-Since_2011_·_241_Bars%2FDay-2ea44f" alt="Complete 1-Minute Bars Since 2011">
  <img src="https://img.shields.io/badge/Format-Parquet_·_Under_48MB%2FFile-3776AB" alt="Modular Parquet Files">
  <img src="https://img.shields.io/badge/Integrity-Per--File_SHA256-6366F1" alt="Per-File SHA256 Verification">
  <img src="https://img.shields.io/badge/Sync-AI_Agent_Ready-0EA5E9" alt="AI Agent Incremental Sync">
  <img src="https://img.shields.io/badge/Access-Free_·_No_Registration-success" alt="Free No Registration">
</p>

<p>
  <a href="#free-download">Download</a> ·
  <a href="#why-this-dataset">Highlights</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#directory-layout">What's Included</a> ·
  <a href="#schema--conventions">Schema</a> ·
  <a href="#code-examples">Code Examples</a> ·
  <a href="https://insogao.github.io/a-stock-quark/en/ai-agents.html">AI Agent Sync</a>
</p>

</div>

---

## Free Download

| Resource | Contents | Access |
|---|---|---|
| **Main China A-Share Dataset** | Stock 1-minute & daily OHLCV bars, **ETF 1-minute bars since 2015**, ex-dividend adjustment factors, broad-market indices (SSE Composite, CSI 300, CSI 500, CSI 1000, STAR 50, ChiNext, etc.), plus reference tables (incl. delisted, ST/*ST, suspensions, price limits, market cap/turnover, Shenwan 2014 & 2021, chips, unlocks, shareholder trades, BSE code map) — ready for backtesting | 👉 [**Open Quark Drive**](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8) (passcode `D7f8` auto-filled) |
| **Live Data Portal** | Live file counts, row counts, column schemas, units, yearly coverage tables, verification benchmarks, and runnable code snippets refreshed automatically after every trading close | 👉 [**insogao.github.io/a-stock-quark/en/**](https://insogao.github.io/a-stock-quark/en/) ([简体中文](https://insogao.github.io/a-stock-quark/)) |
| **Bonus · Level-2 High-Frequency (10-Level Order Book & Ticks)** | Full-market 10-level order book snapshots, tick-by-tick order submissions, and tick trades for Sep–Nov 2026 (CSV covering stocks, ETFs & convertible bonds, plus Nov stocks Parquet), free offline download | 👉 [**Open Quark Drive**](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV) (passcode `dZqV` auto-filled) |
| **Chinese Financial News Corpus** | 14.1 million Chinese records since 2021: full-text newswire flashes, A-share filing titles with PDF links, headlines and CCTV news transcripts. Updated daily; for sentiment analysis, news factors and LLM training | 👉 [**Open Quark Drive**](https://pan.quark.cn/s/f7df62152196?pwd=9J1X) (passcode `9J1X` pre-filled) · [Details](https://insogao.github.io/a-stock-quark/en/news-corpus.html) |
| **Quant Paper Library (Chinese notes)** | 3,501 quant finance papers from arXiv in 14 topics, each with a Chinese title and a one-line summary; 342 use A-share data, 932 include the PDF. | 👉 [**Open Quark Drive**](https://pan.quark.cn/s/3b972942aeda?pwd=NuRa) (passcode `NuRa`) · [Search online (Chinese)](https://insogao.github.io/a-stock-quark/papers.html) |

> 💡 **Can't find the data you need?** [Request it here](https://github.com/insogao/a-stock-quark/issues/new?template=1-data-request.yml) with the instrument, frequency and date range. If someone has already asked, add a 👍; popular requests are considered first.

<!-- DATA_STATUS_START -->
> **Live Data Range & Status** (auto-refreshed every trading close): ![Coverage 2011-01-04 to 2026-12-31](https://img.shields.io/badge/Coverage-2011--01--04%20to%202026--12--31-brightgreen) · Market bars **`2011-01-04` to `2026-12-31`** (broad-market index daily bars since `2005-01-04`) · `1734` files (`44.77 GB`) · Last updated **`2027-01-02 19:03`** (CST / UTC+8) · Full tables on the [English Data Portal](https://insogao.github.io/a-stock-quark/en/) & [`data_status.json`](data_status.json)
<!-- DATA_STATUS_END -->

<a id="packs"></a>

## Year and Two-Month Packs (for smaller cloud drives)

<!-- PACKS_START -->
The main dataset is about 45 GB, updated daily at the same link. If your drive is short on space or you only need certain years, save these packs instead. Each pack has its own link:

- **Year packs**: 2011 to 2026, one per year, 1.4–5 GB each.
- **Two-month packs**: from 2027, one every two months with only those months, and the current one is updated every trading day. A full-year 2027 pack will follow once the year ends.

Packs use the same folders and format as the main dataset, so you can put several packs into one folder and use them together (once a full-year pack is out, let it replace that year's two-month packs). Every file is under 50 MB.

| Pack | Size | Link |
|---|---|---|
| Jan–Feb 2027 | updated every trading day | Opens after the first trading day of January |
| 2026 | 5.0 GB | [Open](https://pan.quark.cn/s/72dcb6220e50?pwd=V87K) |
| 2025 | 4.6 GB | [Open](https://pan.quark.cn/s/add8f24b726d?pwd=ASZk) |
| 2024 | 4.2 GB | [Open](https://pan.quark.cn/s/9824ce7b623b?pwd=j9Gb) |
| 2023 | 3.9 GB | [Open](https://pan.quark.cn/s/ff20ff3ab580?pwd=BhRa) |
| 2022 | 3.8 GB | [Open](https://pan.quark.cn/s/729917c9a5e1?pwd=n4WJ) |
| 2021 | 3.4 GB | [Open](https://pan.quark.cn/s/8c5879ce2184?pwd=jrZ4) |
| 2020 | 3.1 GB | [Open](https://pan.quark.cn/s/8fdfa715f603?pwd=frac) |
| 2019 | 2.6 GB | [Open](https://pan.quark.cn/s/800c2ecbb1ce?pwd=cM35) |
| 2018 | 2.3 GB | [Open](https://pan.quark.cn/s/e47c90b4b348?pwd=uxVS) |
| 2017 | 2.2 GB | [Open](https://pan.quark.cn/s/b32eb81d5a5b?pwd=1e2n) |
| 2016 | 2.1 GB | [Open](https://pan.quark.cn/s/cde09cef52d1?pwd=SbVh) |
| 2015 | 2.0 GB | [Open](https://pan.quark.cn/s/241ac83be8ba?pwd=cHwX) |
| 2014 | 1.6 GB | [Open](https://pan.quark.cn/s/c54eb43ea379?pwd=qpad) |
| 2013 | 1.6 GB | [Open](https://pan.quark.cn/s/e01a028cd430?pwd=yea9) |
| 2012 | 1.4 GB | [Open](https://pan.quark.cn/s/f3c273a6a091?pwd=5YyU) |
| 2011 | 1.4 GB | [Open](https://pan.quark.cn/s/0f2a60562aba?pwd=MtTm) |
<!-- PACKS_END -->

**Save a pack to your own drive**: give the link to an AI agent that has the Quark Drive skill and ask it to save the link to your drive, or run the command below (requires a one-time QR login). You can also open the link and save it by hand.

```bash
node "<path/to/quark-drive.cjs>" saveas --url "<pack link>"
```

## Why This Dataset

- **Survivorship-bias-free full market**: Every Shanghai (SSE), Shenzhen (SZSE), and Beijing (BSE) A-share, including all delisted companies, paired with listing/delisting dates, ST/*ST intervals, suspensions, and daily price limits so backtests reflect the real historical investable universe.
- **Complete 1-minute intraday history**: 241 bars every trading day since 2011, from the `09:30` opening call-auction bar through the `15:00` closing bar.
- **Updated every trading day**: New data is appended after each market close. Archived past years and months stay immutable, so daily incremental sync only pulls the few updated files.
- **Byte-level SHA256 verification**: `manifest.json` at the share root records the exact byte size, row count, date range, and SHA256 checksum for every file. Independent tick-level re-aggregation checks confirm 100% exact match on daily OHLC and 99.97% exact match on 1-minute closes (full benchmark on the [Data Quality page](https://insogao.github.io/a-stock-quark/en/quality.html)).
- **Modular on-demand downloads**: Every file is kept under 48 MB and partitioned by year or month — pull a single year of daily bars, one month of 1-minute bars, or the entire archive without downloading unnecessary bulk.
- **Unified schema for modern quant stacks**: 1-minute and daily stock bars share the exact same 8 columns (`ts, symbol, open, high, low, close, volume, amount`) in Apache Parquet — ready out of the box for **Polars, DuckDB, PyArrow, and pandas**.
- **Rich point-in-time reference tables**: Broad-market indices, daily share capital & market cap/turnover, Shenwan industry classifications (2014 & 2021 editions), daily chip distribution, restricted share unlock schedules (including announced future unlocks), and shareholder/insider trades — carrying `available_date` / `ann_date` to eliminate look-ahead bias.
- **Built for AI coding agents**: Hand this repository or [`llms.txt`](https://insogao.github.io/a-stock-quark/llms.txt) to Claude Code, Codex, or OpenCode to selectively sync, verify SHA256 checksums, and keep your local copy up to date automatically.

<p align="center">
  <img src="assets/coverage_by_year.png" alt="Number of active China A-share stocks per year including delisted companies" width="760">
</p>

| | a-stock-quark | Building Your Own Pipeline |
|---|---|---|
| **Cost & Access** | Free, no registration | Custom scrapers, rate limits, and schema maintenance |
| **1-Minute Bars** | Since 2011, complete 241 bars/day | History depth and completeness vary widely |
| **Delisted Stocks** | Fully preserved with listing/delisting dates & ST intervals | Requires assembling historical delisting records separately |
| **Daily Updates** | Appended automatically after every trading close | Requires running scheduled jobs and retry logic |
| **Format & Integrity** | Unified Parquet, per-file SHA256 manifest | Requires cleaning, alignment, and custom QA |

---

## Quickstart

### 30-Second Start: Read One Full-Market Daily File

Open the share, navigate to `stock/1d/`, download `2024.parquet` (all China A-share daily bars for 2024 in a single file), place it in your working directory, install `pip install pandas pyarrow`, and run:

```python
import pandas as pd

df = pd.read_parquet("2024.parquet")
df["date"] = pd.to_datetime(df["ts"], unit="ms").dt.date   # ts is Unix milliseconds
cols = ["date", "symbol", "open", "high", "low", "close", "volume", "amount"]
print(df.loc[df["symbol"] == "600000.XSHG", cols].head().to_string(index=False))
```

Output:

```text
      date      symbol  open  high  low  close     volume      amount
2024-01-02 600000.XSHG  6.63  6.65 6.60   6.60 22066700.0 146066304.0
2024-01-03 600000.XSHG  6.59  6.65 6.59   6.64 18203600.0 120639706.0
2024-01-04 600000.XSHG  6.64  6.67 6.55   6.62 28885900.0 190580610.0
2024-01-05 600000.XSHG  6.60  6.76 6.59   6.68 44421300.0 296976886.0
2024-01-08 600000.XSHG  6.68  6.71 6.56   6.59 37520300.0 247977825.0
```

### Automated Incremental Sync with AI Coding Agents

Share this repository URL or the [For AI Agents guide](https://insogao.github.io/a-stock-quark/en/ai-agents.html) (machine-readable entry: [`llms.txt`](https://insogao.github.io/a-stock-quark/llms.txt), [`catalog.json`](https://insogao.github.io/a-stock-quark/catalog.json)) with your local AI assistant (Claude Code, Codex, OpenCode, etc.) and prompt:

> "Follow `a-stock-quark`'s instructions to sync daily bars, adjustment factors, and the trading calendar into `./a-stock-data`."

The agent downloads only your selected prefixes, verifies every file's SHA256 against `manifest.json`, and re-running on future trading days pulls only newly added or updated files. Full step-by-step instructions are in [For AI Agents](https://insogao.github.io/a-stock-quark/en/ai-agents.html) and [使用方法.md](使用方法.md).

<details>
<summary>Run the CLI sync yourself (one command for Windows / macOS / Linux)</summary>

```bash
python sync_datahub.py --cli "<path/to/quark-drive.cjs>" --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" --local-dir "./a-stock-data" --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet
```

For statements and daily valuation only, use these prefixes; `--prefix fundamental/` gets every fundamental table:

```bash
python sync_datahub.py --cli "<path/to/quark-drive.cjs>" --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" --local-dir "./a-stock-data" --prefix fundamental/financials_pit/ --prefix fundamental/valuation_daily/
```

- `--cli` points to `quark-drive.cjs` from the official Quark Drive tool [`quark-clouddrive/quarkclouddrive_offical`](https://github.com/quark-clouddrive/quarkclouddrive_offical); setup details are on the [For AI Agents](https://insogao.github.io/a-stock-quark/en/ai-agents.html) page.
- Pass multiple `--prefix` arguments to sync only the directories/files you need; omit all `--prefix` flags to sync the entire dataset.
- Re-run the exact same command after any trading close for incremental daily updates.

</details>

---

## Directory Layout

Every data file on the share is stored in Apache Parquet:

```text
manifest.json                               # File manifest: size, rows, date range, SHA256 for every file
stock/
  1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # 1-minute OHLCV bars, split monthly into < 48 MB parts
  1d/<YYYY>.parquet                         # Daily OHLCV bars, one file per year
  adj_factor/<YYYY>.parquet                 # Ex-rights / ex-dividend adjustment factors, one file per year
  auction_open/<YYYY>.parquet               # Opening call auction: price, volume, turnover (from 2025)
etf/
  1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # ETF 1-minute bars (from 2015, incl. delisted), same format as stocks
index/
  1d/<code>.parquet                         # Broad-market index daily bars, one file per index
  1m/<code>/<YYYY>.parquet                  # Broad-market index 1-minute bars, one file per index per year
reference/
  trade_calendar.parquet                    # Trading calendar (incl. published future holiday schedule)
  securities_master.parquet                 # Securities master (incl. delisted): listing/delisting dates, board, reason
  name_history.parquet                      # Historical short-name changes
  st_history.parquet                        # ST / *ST risk-warning intervals
  price_limits/<YYYY>.parquet               # Daily limit-up / limit-down prices
  share_capital.parquet                     # Share-capital change events (point-in-time with ann_date / available_date)
  share_capital_daily/<YYYY>.parquet        # Daily share counts, total/float market cap, free-float turnover
  bse_code_map.parquet                      # Beijing Stock Exchange legacy-to-920xxx code mapping
  suspensions.parquet                       # Full-day suspension records (from 2026-10)
  stock_1m_gaps.parquet                     # Minute-bar gap classification (suspensions, pre-listing, IPO day, post-delist)
  sw_member_2014.parquet                    # Shenwan industry classification (2014 edition)
  sw_member_2021.parquet                    # Shenwan industry classification (2021 edition)
  chip_distribution_daily/<YYYY>.parquet    # Daily chip cost distribution & winner rate
  share_unlock_schedule/<YYYY>.parquet      # Restricted share unlock schedules (incl. announced future unlocks)
  shareholder_trades.parquet                # Major shareholder & insider increase/decrease filings
fundamental/
  financials_pit/<YYYY>.parquet             # Financial statements & ratios, split by usable date, revisions kept
  valuation_daily/<YYYY>.parquet            # Daily PE / PB / PS / dividend yield / market cap (half-year files from 2027)
  earnings_forecast/<YYYY>.parquet          # Earnings pre-announcements
  earnings_express/<YYYY>.parquet           # Preliminary earnings reports
  dividends/<YYYY>.parquet                  # Dividends & share distributions, one row per stage
```

Live row counts, date ranges, and year-by-year breakdowns for every table are published on the [Dataset Index](https://insogao.github.io/a-stock-quark/en/datasets/) and refreshed daily.

---

## Fundamentals: Statements, Valuation, Guidance, Dividends

In the `fundamental/` folder of the main dataset, same link. **Every record says when it became usable**, so a backtest never sees a report before it was published.

| Folder | Content | From | Size |
|---|---|---|---|
| `financials_pit/` | Revenue, profit, balance sheet, cash flow, ROE, ROIC, margins, YoY growth, single-quarter and trailing-twelve-month values | 1995 | ~350k rows |
| `valuation_daily/` | Daily PE, PB, PS, dividend yield and market cap per stock | 2011 | ~14.4M rows |
| `earnings_forecast/` | Earnings pre-announcements: type, profit range, stated reason | 2002 | ~125k rows |
| `earnings_express/` | Preliminary earnings published ahead of the full report | 2005 | ~28k rows |
| `dividends/` | Dividends and share distributions: proposal, approval, implementation, with record / ex / pay dates | 1991 | ~270k rows |

- `report_period`: fiscal period end. `announcement_date`: publication day (no time of day). `revision_date`: publication day of this version's figures.
- `available_date`: **first usable day in a backtest**, the next trading day after publication. Filter with `available_date <= t`.
- `is_restatement` / `version_seq`: whether the row is a revision / its version number (0 = first).
- `original_overwritten`: the first-published figures were later replaced and only the corrected ones survive (about 1.7% of rows).
- Amounts are in CNY; ROE, margins, YoY and dividend yield are percentages. A negative PE means a loss.
- Files are split by **usable date**, not by fiscal period: a revision published this year goes into this year's file and older files stay unchanged. Read all years together.

---

## Chinese Financial News Corpus

A separate share (0.84 GB) that uses the same symbols as the price data. Counts as of 2026-12-22:

| Path | Content | Records | Columns |
|---|---|---|---|
| `flash_news/<YYYY>/<YYYY-MM>.parquet` | Newswire flashes, full text, 9 outlets | 7,318,059 | `time` `media` `channel` `title` `content` |
| `announcements/<YYYY>.parquet` | Company filing titles and PDF links | 4,246,169 | `ann_date` `symbol` `name` `title` `url` |
| `headlines/<YYYY>.parquet` | News headlines | 2,507,093 | `time` `media` `title` `url` |
| `cctv_news/<YYYY>.parquet` | CCTV Xinwen Lianbo transcripts | 31,769 | `date` `title` `content` |

All text is Chinese. Outlets start at different dates, so compare counts per outlet. [Download](https://pan.quark.cn/s/f7df62152196?pwd=9J1X) · [Full notes](https://insogao.github.io/a-stock-quark/en/news-corpus.html)

---

## Schema & Conventions

### Stock Market Bars: `stock/1m` & `stock/1d` (Identical 8 Columns)

| Column | Type | Unit / Convention |
|---|---|---|
| `ts` | int64 | Unix timestamp in milliseconds (UTC axis; Beijing Time = UTC+8). For 1-minute bars, `ts` is the bar **END** time: `09:30` is the opening call-auction bar, `09:31` covers `09:30:00–09:30:59`, 241 bars/day through `15:00`. For daily bars, `ts` is `00:00 UTC` of the trading date |
| `symbol` | string | 6-digit code + exchange suffix: `.XSHG` (Shanghai / SSE), `.XSHE` (Shenzhen / SZSE), `.XBSE` (Beijing / BSE), e.g. `600000.XSHG` |
| `open` / `high` / `low` / `close` | double | CNY, raw unadjusted price |
| `volume` | double | Shares |
| `amount` | double | CNY (turnover) |

- Rows inside each file are sorted by `(symbol, ts)`.
- **Exchange suffixes**: Stock bars and reference tables use `.XSHG` / `.XSHE` / `.XBSE`; `stock/adj_factor/` uses `.SH` / `.SZ` / `.BJ` (map `.SH → .XSHG`, `.SZ → .XSHE`, `.BJ → .XBSE`; drop the few `.NQ` NEEQ rows that have no A-share bar counterpart); index files use `.SH` (Shanghai), `.SZ` (Shenzhen), and `.CSI` (CSI).

### Broad-Market Indices

- `index/1d/<code>.parquet`: `date` + `open/high/low/close/volume/amount` (SSE Composite `000001.SH`, CSI 300 `000300.SH`, STAR 50 `000688.SH`, CSI 1000 `000852.SH`, CSI 500 `000905.SH`, SZSE Component `399001.SZ`, ChiNext `399006.SZ`, CNI 2000 `399303.SZ`, CSI 2000 `932000.CSI`). Prices are in index points, `volume` in shares, `amount` in CNY.
- `index/1m/<code>/<YYYY>.parquet`: Exact same 8 columns as stock 1-minute bars, with `ts` as bar END time and 241 bars/day.

### Adjustment Factors: `stock/adj_factor/<YYYY>.parquet`

Three columns: `symbol`, `date`, `adj_factor` (cumulative adjustment factor). Each ex-rights / ex-dividend event adds one row.

1. **Load all years**: Match each trading day to the most recent factor on or before that date (`join_asof(..., strategy="backward")` in Polars). `2011.parquet` includes opening carry-forward rows so every stock has a valid factor from the first day of 2011; stocks with no ex-events default to `1.0`.
2. **Backward-adjusted price (HFQ)** = `raw_price × adj_factor` (historical series stays fixed). **Forward-adjusted price (QFQ)** = `raw_price × adj_factor(t) / adj_factor(anchor_date)` (recomputed across history whenever a new ex-date occurs).
3. Apply adjustment factors to prices only — leave `volume`, `amount`, and turnover unadjusted.

```python
# pip install polars; run from your local data root (e.g. ./a-stock-data)
import polars as pl

# Load one year of daily bars and derive trading date
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# Load ALL years of adjustment factors and map .SH/.SZ/.BJ -> .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\.SH$", ".XSHG")
                         .str.replace(r"\.SZ$", ".XSHE")
                         .str.replace(r"\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

# Backward asof-join each bar to its latest ex-date factor to compute backward-adjusted close
px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG").select("date", "close", "adj_factor", "close_hfq").tail())
```

### Additional Conventions

- **Suspensions**: From `2026-10` onward, full-day suspensions are stored in `reference/suspensions.parquet`, and every security-day with fewer than 241 minute bars is classified in `reference/stock_1m_gaps.parquet` (suspension, pre-listing, IPO day, post-last-seen). Through `2026-09`, full-day suspensions appear as 241 zero-volume flat minute bars.
- **Price limits**: `reference/price_limits/` provides daily limit-up / limit-down prices, with `limit_basis` tagging `official` (exchange-published), `computed` (rule-based), or `none` (no daily price limit).
- **Beijing Stock Exchange (BSE)**: Current symbols use `920xxx.XBSE`. Legacy-to-current code mappings live in `reference/bse_code_map.parquet`, and `pre_bse_cutoff_date` in `reference/securities_master.parquet` separates the former NEEQ select-tier phase.
- **Point-in-time filtering (no look-ahead bias)**: Filter with `available_date <= t` on tables carrying `available_date`, and `ann_date <= t` on tables carrying `ann_date`, ensuring backtests only consume information publicly available at time `t`.
- **Integrity verification**: Compare file size and SHA256 against `manifest.json` (`sync_datahub.py` verifies every downloaded file automatically).

---

## Code Examples

```python
# pip install polars; run from your local data root (e.g. ./a-stock-data)
import polars as pl

# One month of 1-minute bars: scan all monthly parts, filter one stock, convert ts to Beijing Time
bars = (pl.scan_parquet("stock/1m/2024/2024-03.*.parquet")
          .filter(pl.col("symbol") == "600000.XSHG")
          .with_columns(pl.from_epoch("ts", time_unit="ms")
                          .dt.replace_time_zone("UTC")
                          .dt.convert_time_zone("Asia/Shanghai")
                          .alias("bar_end"))        # bar_end = bar END timestamp
          .collect())
print(bars.select("bar_end", "open", "high", "low", "close", "volume").head())
print("2024-03 total 1-minute bars:", bars.height)

# Full year of 1-minute bars: lazy scan only materializes the requested stock
year = (pl.scan_parquet("stock/1m/2024/*.parquet")
          .filter(pl.col("symbol") == "600000.XSHG")
          .collect())
print("2024 full-year 1-minute bars:", year.height)

# Reference tables
master = pl.read_parquet("reference/securities_master.parquet")       # Securities master (incl. delisted)
chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet") # Daily chip distribution
unlock = pl.scan_parquet("reference/share_unlock_schedule/*.parquet") # Restricted share unlock schedules
trades = pl.read_parquet("reference/shareholder_trades.parquet")      # Shareholder & insider trades
print("Delisted stocks in master:", master.filter(pl.col("delist_date").is_not_null()).height)
print(chip.filter(pl.col("symbol") == "600000.XSHG").collect().tail(3))
```

March 2024 has 21 trading days, returning `21 × 241 = 5,061` bars. Plotting a single trading day produces:

<p align="center">
  <img src="assets/sample_1m_kline.png" alt="241 1-minute K-line bars for 600000.XSHG on 2024-10-08" width="760">
</p>

---

## Changelog & Feedback

See [CHANGELOG.md](CHANGELOG.md) for full release notes and daily update logs. Need more data? [Submit a data request](https://github.com/insogao/a-stock-quark/issues/new?template=1-data-request.yml). Found an error? [Report a data problem](https://github.com/insogao/a-stock-quark/issues/new?template=2-data-problem.yml).

## Support This Project

If this free, daily-updated China A-share dataset saves you hours of data engineering and cleaning, consider giving the repo a ⭐ **Star** so it's easy to find later and helps more quant researchers discover it.

The dataset is freely open for learning, research, and quantitative strategy development.
