<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/quality.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/quality.md
> Data through: 2026-12-25 · Page generated: 2026-12-27 · Data version: v2.20261227.133734

[Home](index.html) / Data quality

# Data quality and verification

All 1,493 files are registered with a SHA256, row count and date range. Against independent tick data, 110 stocks show a 100% match on daily open/high/low/close and turnover, and a 99.97% exact match on 1-minute closes.

Numbers, not adjectives: every file has a SHA256, and key fields were re-aggregated from independent tick data and compared value by value. Everything below can be recomputed.

- **Current data version**: `v2.20261227.133734`
- **Files**: 1,493
- **Rows**: 3,603,088,876
- **Size**: 42.09 GB
- **Date range**: 2011-01-04 .. 2026-12-25

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## 1. Per-file verification

The file manifest `manifest.json` at the share root lists size, rows, start and end date, status and SHA256 for every file. Compare the size, then the SHA256, and you know the file is intact. Archived history files never change; updating files (the current month of minute bars, the current year of daily bars and so on) gain new data every trading day and the manifest is refreshed with them.

## 2. Independent tick cross-check

On 2026-11-10, 110 stocks were sampled. Independent tick trades and snapshots were aggregated into 1-minute and daily bars and compared value by value with this dataset:

| Comparison | Sample | Result |
| --- | --- | --- |
| Daily open/high/low/close | 110 stocks | 100% exactly equal |
| Daily turnover | 110 stocks | 100% equal (relative error about 1e-8) |
| Daily volume | 110 stocks | 100% within 49 shares |
| 1-minute close | 110 stocks | 99.97% exactly equal |
| 1-minute volume | 110 stocks | 99.85% within 100 shares |

## 3. Minute versus daily consistency

1-minute and daily bars for the same trading day are checked against each other across the whole market:

| Comparison | Scope | Result |
| --- | --- | --- |
| First 1-minute open vs daily open | Whole market | 98.0% match |
| Summed 1-minute volume vs daily volume | Whole market | 0.002% median relative gap; 99.86% of stock-days within 2% |

## 4. Timestamp convention

The 1-minute `ts` is the bar's **end** time: `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. The independent check confirms it: a snapshot at time t belongs to bar `floor(t / 1m) + 1`. The daily `ts` is 00:00 UTC of that date in milliseconds.

## 5. Change log

- **2026-12-09** — First public release.
- **2026-12-12** — Layout moved to small files split by year and month; per-file size check found 0 missing and 0 mismatched files.
- **2026-12-27** — Added fundamentals: statements with revisions kept, daily PE / PB / PS / dividend yield, pre-announcements, preliminary earnings and dividends.
- **2026-12-14** — Added chip distribution, unlock schedule and shareholder-trade tables, plus 1-minute bars for broad indices.
- **2026-12-15** — Site refresh: share links carry the passcode and every number on the pages comes from the file manifest.

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
