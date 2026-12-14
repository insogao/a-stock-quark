<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/quality.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/quality.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../en/index.html) / Data quality

# Data quality and verification

This page reports recomputable checks: all 1,275 files are registered with a SHA256, row count and date range, and in the independent tick cross-check of 2026-11-10, 110 stocks show a 99.97% exact match on 1-minute closes, 99.85% of volumes within 100 shares, and a 100% match on daily open/high/low/close. The data is downloadable from the v2 public share on Quark Drive (passcode b9dp).

The published tree does not rely on adjectives. Every file has a SHA256, conventions live in the schema and docs, and the key numbers are cross-checked against independent tick aggregation and internal consistency. Here is what you can recompute.

- **Current data version**: **`v2.20261214.005535`**
- **Files**: **1,275**
- **Rows**: **3,568,081,090**
- **Size**: **41.17 GB**
- **Date range**: **2011-01-04 .. 2026-12-10**

## 1. Per-file verification

`manifest.json` records `size`, `rows`, `min_date` / `max_date`, `state` and `sha256` for every file, and is the single source of truth for downloads and sync. Compare `size` first, then `sha256`; `sealed` files never change while `open` files are still being appended. If a check fails, wait a minute or two and re-fetch both the manifest and the file instead of treating a transient upload state as corruption.

## 2. Independent tick-level cross-check

On 2026-11-10, 120 codes were sampled and 116 were usable (6 were convertible bonds and excluded from the stock comparison). Independent tick trades and snapshots were aggregated into 1-minute and daily bars, then compared value by value with this dataset. The sample is used only for match rates, never for market statistics.

| Comparison | Sample | Result |
| --- | --- | --- |
| 1-minute close vs independent tick aggregation | 110 stocks | 99.97% exactly equal |
| 1-minute volume vs independent tick aggregation | 110 stocks | 99.85% within 100 shares |
| Daily OHLC vs independent tick aggregation | 110 stocks | 100% exactly equal |
| Daily amount vs independent tick aggregation | 110 stocks | 100% equal (relative error about 1e-8) |
| Daily volume vs independent tick aggregation | 110 stocks | 92.7% exactly equal; the rest differ by an odd-lot remainder of 24–49 shares |
| First 1-minute open vs daily open | Full market | 98.0% match |
| Summed 1-minute volume vs daily volume | Full market | 0.002% median relative gap; 99.86% within 2% |

## 3. Internal consistency

For the same trading day, 1-minute and daily bars are checked against each other: the first minute open should equal the daily open, and summed minute volume should be close to daily volume. Differences come mainly from odd lots and after-hours fixed-price trades, which are a known convention rather than random noise.

| Comparison | Result |
| --- | --- |
| First minute open | 98.0% match with the daily open |
| Volume aggregation | 0.002% median relative gap; 99.86% of stock-days within 2% |
| Source of differences | Odd lots and after-hours fixed-price trades, known and explainable |

## 4. Timestamp convention

The 1-minute `ts` is the bar's **end** time, not its start. `09:30` is the opening call-auction bar; the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. The independent check confirms this rule: a snapshot at time t belongs to bar `floor(t / 1m) + 1`. The daily `ts` is 00:00 UTC of that date in milliseconds.

## 5. Sealed holdout

Data from `2026-10-01` onward is used only for holdout evaluation and is excluded from training, tuning, feature selection and any in-sample fitting. It is published as usual, but the user keeps the boundary: slice with `ts < 2026-10-01` when loading for modelling and open it only for evaluation. The same applies to reference tables by `date` / `unlock_date` / `ann_date` falling on or after 2026-10-01.

## 6. Known boundaries

Minute bars are aggregated from matching snapshots, not tick trades. Use the reference tables for suspensions, price limits, ST status and name changes instead of inferring them from prices. Index bars are index levels, and Shenzhen index volume/amount cover constituents. The three reference tables added on 2026-12-14 (chip distribution, unlock schedule, shareholder trades) have no pre-migration version and carry `verified_against_legacy = false`; every other file was checked day by day against the pre-migration data.

## 7. Change log

- **2026-12-09** — First public release with a unified `history/` + `daily/` layout; every rolling minute part stayed under 48 MB.
- **2026-12-12** — The publish tree moved to the v2 layout with monthly parts; per-file size check found 0 missing and 0 mismatched files.
- **2026-12-14** — Added chip distribution, unlock schedule and shareholder-trade tables; the whole tree held 1,275 files / 41.17 GB.
- **2026-12-15** — v2 became the only updated tree; v1 is frozen at 2026-12-10 and kept for historical downloads.

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
