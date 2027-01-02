<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/ -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/index.md
> Data through: 2026-12-31 · Page generated: 2027-01-02 · Data version: v2.20270102.190320

[Home](../index.html) / Datasets

# Datasets

27 datasets: 7 quote / index sets, 5 fundamental tables and 15 reference tables, 1,734 files and 44.77 GB in total, with 1-minute and daily bars from 2011-01-04 to 2026-12-31. Free download, no registration.

Stock 1-minute bars, daily bars and adjustment factors are updated after every trading close; index and reference tables are updated in batches, with each table's latest date shown below. Every dataset page has column notes, yearly coverage and runnable read code.

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## What is included

1-minute bars, daily bars and adjustment factors for every Shanghai, Shenzhen and Beijing A-share, delisted names included; daily bars for 9 broad indices and 1-minute bars for 6; 15 reference tables covering the securities master, trading calendar, price limits, ST intervals, suspensions, share capital and market value, Shenwan industries, chip distribution, unlock schedules and shareholder trades; plus Level-2 10-level and tick data for September–November 2026 (ETFs and convertible bonds included).

Filter datasets (name, path, keyword)

| Dataset | Path | Date range | Rows | Files | Updates | Detail |
| --- | --- | --- | --- | --- | --- | --- |
| [A-share 1-minute bars (2011–2026)](stock-1m.html) | `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2011-01-04 .. 2026-12-31 | 3,529,346,234 | 1,164 | Updated every trading day | [Detail](stock-1m.html) |
| [A-share daily bars (2011–2026)](stock-1d.html) | `stock/1d/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | Updated every trading day | [Detail](stock-1d.html) |
| [Adjustment factors (ex-date events)](adj-factor.html) | `stock/adj_factor/<YYYY>.parquet` | 1900-01-01 .. 2026-12-31 | 58,558 | 16 | Updated every trading day (new rows on ex-dates) | [Detail](adj-factor.html) |
| [Opening call auction (2025–2026)](auction-open.html) | `stock/auction_open/<YYYY>.parquet` | 2025-01-16 .. 2026-12-31 | 2,595,505 | 2 | Updated every trading day | [Detail](auction-open.html) |
| [ETF 1-minute bars (2015–2026)](etf-1m.html) | `etf/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2015-01-05 .. 2026-12-31 | 403,726,698 | 234 | Updated every trading day | [Detail](etf-1m.html) |
| [Broad-market index daily bars (9 indices)](index-1d.html) | `index/1d/<code>.parquet` | 2005-01-04 .. 2026-12-31 | 39,482 | 9 | Updated in batches | [Detail](index-1d.html) |
| [Broad-market index 1-minute bars (6 indices)](index-1m.html) | `index/1m/<code>/<YYYY>.parquet` | 2011-01-04 .. 2026-11-30 | 4,766,016 | 82 | Updated in batches | [Detail](index-1m.html) |
| [Financial statements and ratios (point-in-time)](financials.html) | `fundamental/financials_pit/<YYYY>.parquet` | 1995-07-05 .. 2026-12-16 | 354,825 | 33 | Updated every trading day | [Detail](financials.html) |
| [Daily PE / PB / PS (2011–2026)](valuation-daily.html) | `fundamental/valuation_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | Updated every trading day | [Detail](valuation-daily.html) |
| [Earnings pre-announcements](earnings-forecast.html) | `fundamental/earnings_forecast/<YYYY>.parquet` | 2002-04-16 .. 2026-12-31 | 125,775 | 26 | Updated every trading day | [Detail](earnings-forecast.html) |
| [Preliminary earnings](earnings-express.html) | `fundamental/earnings_express/<YYYY>.parquet` | 2005-04-19 .. 2026-11-06 | 28,588 | 22 | Updated every trading day | [Detail](earnings-express.html) |
| [Dividends and share distributions](dividends.html) | `fundamental/dividends/<YYYY>.parquet` | 1991-02-26 .. 2027-01-01 | 272,207 | 37 | Updated every trading day | [Detail](dividends.html) |
| [Trading calendar (1990–2027)](trade-calendar.html) | `reference/trade_calendar.parquet` | 1990-12-19 .. 2027-12-31 | 9,040 | 1 | Updated in batches | [Detail](trade-calendar.html) |
| [Securities master (including delisted)](securities-master.html) | `reference/securities_master.parquet` | 1990-12-10 .. 2026-12-08 | 5,965 | 1 | Updated in batches | [Detail](securities-master.html) |
| [Security short-name history](name-history.html) | `reference/name_history.parquet` | 2010-01-04 .. 2026-09-30 | 9,611 | 1 | Updated in batches | [Detail](name-history.html) |
| [ST status intervals](st-history.html) | `reference/st_history.parquet` | 1998-04-28 .. 2026-12-24 | 2,847 | 1 | Updated in batches | [Detail](st-history.html) |
| [Daily price limits (2011–2026)](price-limits.html) | `reference/price_limits/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,455,642 | 16 | Updated in batches | [Detail](price-limits.html) |
| [Share-capital change events (point-in-time)](share-capital.html) | `reference/share_capital.parquet` | 2008-12-25 .. 2026-09-30 | 394,914 | 1 | Updated in batches | [Detail](share-capital.html) |
| [Daily share capital and market value](share-capital-daily.html) | `reference/share_capital_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-31 | 14,257,413 | 16 | Updated in batches | [Detail](share-capital-daily.html) |
| [BSE legacy code map](bse-code-map.html) | `reference/bse_code_map.parquet` | — (mapping table) | 337 | 1 | Updated in batches | [Detail](bse-code-map.html) |
| [Suspension days (from 2026-10)](suspensions.html) | `reference/suspensions.parquet` | 2026-10-08 .. 2026-12-31 | 441 | 1 | Updated in batches | [Detail](suspensions.html) |
| [1-minute gap classification (from 2026-10)](stock-1m-gaps.html) | `reference/stock_1m_gaps.parquet` | 2026-10-08 .. 2026-12-07 | 492 | 1 | Updated in batches | [Detail](stock-1m-gaps.html) |
| [SW industry membership, 2014 edition](sw-member-2014.html) | `reference/sw_member_2014.parquet` | 1990-12-10 .. 2021-12-13 | 6,175 | 1 | Historical edition (succeeded by the 2021 edition from 2021-12) | [Detail](sw-member-2014.html) |
| [SW industry membership, 2021 edition](sw-member-2021.html) | `reference/sw_member_2021.parquet` | 1986-12-20 .. 2026-11-12 | 7,766 | 1 | Updated in batches | [Detail](sw-member-2021.html) |
| [Chip distribution (2018–2026)](chip-distribution.html) | `reference/chip_distribution_daily/<YYYY>.parquet` | 2018-01-02 .. 2026-12-31 | 9,794,684 | 9 | Updated in batches | [Detail](chip-distribution.html) |
| [Share unlock schedule (2010–2034)](share-unlock.html) | `reference/share_unlock_schedule/<YYYY>.parquet` | 2010-01-04 .. 2034-01-20 | 5,372,532 | 25 | Updated in batches | [Detail](share-unlock.html) |
| [Shareholder increases and decreases](shareholder-trades.html) | `reference/shareholder_trades.parquet` | 2010-01-04 .. 2027-01-01 | 356,433 | 1 | Updated in batches | [Detail](shareholder-trades.html) |

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
