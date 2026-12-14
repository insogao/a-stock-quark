<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/ -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/index.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

2011-01-04 → 2026-12-10 · 1,275 files · 41.17 GB

# China A-share 1-minute K-line history (2011–2026)

a-stock-quark is a free, public China A-share market dataset: 1,275 Parquet files, 41.17 GB and 3,568,081,090 rows, with 1-minute and daily bars from 2011-01-04 to 2026-12-10, 5,957 securities including delisted names, 15 reference tables and a Level-2 trial package. Download it from the v2 public share on Quark Drive (passcode b9dp); it is updated after each trading close with no account required.

A completely free China A-share dataset: 1,275 Parquet files, 41.17 GB and 3,568,081,090 rows, with 1-minute and daily bars from 2011-01-04 to 2026-12-10, 5,957 securities including delisted names, and 15 reference tables. Every file is publicly downloadable without an account, and the tree is updated after each trading close.

[Open the share link](https://pan.quark.cn/s/751796d2385a) [Browse all datasets](../en/datasets/index.html)

- **Data files**: **1,275** — Parquet files, largest 46.1 MB
- **Total size**: **41.17 GB** — every file under 48 MB
- **Total rows**: **3,568,081,090** — 1-minute + daily + reference
- **Date span**: **2011-01-04 → 2026-12-10** — 1-minute and daily bars
- **Securities**: **5,957** — including delisted names
- **Update**: **Every trading day** — around 17:00 CST

## Read your first bar in 3 lines of Python

Run `pip install "polars[pyarrow]"`, place the share root on the current path, then:

```python
import polars as pl

lf = pl.scan_parquet("stock/1m/**/*.parquet")
print(lf.filter(pl.col("symbol") == "600000.XSHG").head(10).collect())
```

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Why this data can be trusted

- **Per-file SHA256.** `manifest.json` is the single source of truth for size, rows, date range, state and hash. `sealed` files never change, and every download can be verified byte for byte.
- **Independent tick-level cross-check.** Against independently aggregated ticks for 110 stocks: 99.97% of 1-minute closes match and 99.85% of volumes agree within 100 shares; daily open/high/low/close match 100%.
- **Internal consistency.** The first 1-minute open matches the daily bar for 98.0% of cases; aggregated 1-minute volume differs from daily volume by a 0.002% median relative gap, with 99.86% of stock-days within 2%.
- **Event-based adjustment factors.** Factors are cumulative ratios, so past adjusted values do not change when a new ex-date arrives; tables with `available_date` are read as of the version visible at the time.
- **Sealed holdout.** Data from 2026-10-01 onward is for holdout evaluation only and is excluded from training, tuning and feature selection; the user keeps that boundary.
- **Incremental sync.** All 1,275 files are under 48 MB (largest 46.1 MB), so a daily sync only needs the changed files listed in the manifest.

This page and every dataset page list checkable columns, row counts and date ranges. The numbers are regenerated from `manifest.json` on each build.

## What is inside

- ****1-minute bars**** — 3,509,183,692 rows — from 2011-01-04, split by month
- ****Daily bars**** — 14,371,980 rows — one file per year
- ****Reference tables**** — 15 tables / 77 files — master, calendar, limits, capital, industry, unlocks
- ****Index bars**** — 9 broad indices — 39,356 rows

## Read this before you start

- The 1-minute `ts` is the bar END time: `09:30` is the call-auction bar, `09:31` covers 09:30:00–09:30:59, and there are 241 bars per day.
- Adjustment factors are a change-event table, not a daily table; align them with a backward asof join on `(symbol, date)`.
- The v2 tree is the only updated version from 2026-12-15. The old v1 link still works but is frozen at 2026-12-10; never merge the two trees.
- A Level-2 trial package for 2026-09 to 2026-11 (10-level snapshots, order submissions and trades) is released separately and is not part of v2.

[View the Level-2 trial package](../en/l2-trial.html)

[See the verification method and cross-check results](../en/quality.html)

[Read the FAQ](../en/faq.html)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
