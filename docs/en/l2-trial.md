<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/l2-trial.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/l2-trial.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../en/index.html) / L2 trial

Trial release · separate from the v2 tree

# Level-2 10-level snapshots and tick-by-tick detail (3-month trial)

The Level-2 trial covers 2026-09 to 2026-11, 59 trading days, with 10-level snapshots, order submissions and trades; the CSV package includes ETFs and convertible bonds, and a stocks-only Parquet rebuild is available for 2026-11. Free download from Quark Drive (https://pan.quark.cn/s/fb9b51845360, passcode dZqV), released separately from the v2 tree.

This is a trial attachment outside the main publish tree: 2026-09 (21 trading days), 2026-10 (17) and 2026-11 (21), 59 trading days in total with none missing. It adds the order-book depth and tick detail that the v2 minute bars do not carry, and reports recomputable match rates from the independent check on 2026-11-10.

- **Months covered**: **2026-09 to 2026-11**
- **Trading days**: **59**
- **Contents**: **10-level snapshots · orders · trades**
- **Formats**: **CSV / Parquet**
- **Price unit**: **x10000**
- **Volume unit**: **shares**

**Download the Level-2 trial package**

Released separately from the v2 tree. The trial covers 2026-09 to 2026-11 with 10-level snapshots, order-by-order submissions and trades; pick a format first.

[Open the trial share link](https://pan.quark.cn/s/fb9b51845360) Passcode **dZqV**

`202609/` · `202610/` · `202611/` · CSV + Parquet

## Formats and coverage

The two formats cover different ground; pick one first:

| Format | Months | Universe | Layout |
| --- | --- | --- | --- |
| CSV raw package | 2026-09 to 2026-11 | Stocks, ETFs, convertible bonds | Three files per code per trading day: 10-level snapshots, orders, trades |
| Parquet rebuild | 2026-11 only | Stocks only | Unified column names and types for direct scans; no ETFs or convertible bonds |

## Coverage by month

| Month | Trading days | Status |
| --- | --- | --- |
| `2026-09` | 21 | none missing |
| `2026-10` | 17 | none missing |
| `2026-11` | 21 | none missing |
| **Total** | **59** | none missing |

## What is inside

Every code, every trading day, carries three record types:

| Record type | Contents |
| --- | --- |
| 10-level snapshot | Last price, volume and turnover; bid/ask levels 1–10 with price, size and order counts; cumulative bid/ask size and more |
| Order submission | Sequence, time, type, price and size for every order; type codes differ between Shenzhen and Shanghai |
| Trade | Sequence, time, price, size and aggressor side (buy/sell) for every trade |

## Units and time convention

- Prices are integers: actual price = field / 10000 CNY. Do not mix them with v2's CNY fields without converting.
- Volume is already in shares; do not multiply by 100.
- 10 levels means bid 1–10 and ask 1–10, each with price, size and order count.
- To build minute bars, aggregate yourself: a snapshot at time t belongs to bar floor(t / 1m) + 1, matching the 241-bar convention in v2.
- Tick tables keep exchange time and sequence as-is; they are not pre-aggregated or resampled.

## Independent cross-check

On 2026-11-10, 120 codes were sampled and 116 were in the package (6 of them convertible bonds); the stock comparison used 110. Independent snapshot and tick aggregation was compared value by value with this dataset:

| Comparison | Sample | Result |
| --- | --- | --- |
| Snapshot timestamps vs independent snapshots | 116 codes | 99.7% identical at the median |
| Price at the same timestamp | 116 codes | 100% equal |
| Cumulative turnover | 116 codes | 100% equal (within CNY 1) |
| Snapshot-aggregated 1m close vs v2 1m | 110 stocks | 99.97% exactly equal |
| Snapshot-aggregated 1m volume vs v2 1m | 110 stocks | 99.85% within 100 shares |
| Trade-aggregated 1d OHLC vs v2 1d | 110 stocks | 100% exactly equal |
| Trade-aggregated 1d turnover vs v2 1d | 110 stocks | 100% equal (relative error about 1e-8) |
| Trade-aggregated 1d volume vs v2 1d | 110 stocks | 92.7% exactly equal; the rest differ by an odd-lot remainder of 24–49 shares |
| Trade-aggregated 1m close vs v2 1m | 110 stocks | 79% (v2 1m is snapshot-aggregated, so minute boundaries differ) |
| Trade-aggregated 1m volume vs v2 1m | 110 stocks | 34% (same method difference) |

The lowest single code is 601319.SH at 83.8%. Lower 1-minute agreement than daily is expected: v2 minute bars are aggregated from snapshots, so trades near a minute boundary land in a neighbouring bar; daily OHLC still matches 100%.

## Trial caveats

- The trial covers only these three months and promises no further updates; the v2 tree remains the source for long-history, daily-incremental data.
- Data from 2026-10-01 onward is sealed holdout: it is provided as usual, but must not be used for training, tuning or feature selection. 2026-09 is not affected.
- The CSV package includes ETFs and convertible bonds (123xxx / 127xxx); v2 `stock/1m` does not include convertible bonds, so filter by code prefix.
- Only 2026-11 has the stocks-only Parquet set; use CSV for 2026-09 and 2026-10.
- The trial package is not listed in `manifest.json` and takes no part in daily incremental sync; verify against the files in the share directory.
- Prices are x10000 integers and volume is in shares, unlike v2's CNY/shares units; convert before mixing.
- This is a trial release, so fields and file naming may change in the next trial; treat v2 as the long-term interface.

The trial and the main dataset are released separately: if your research only needs 1-minute and daily bars, use v2; if you need book depth or tick detail, start with the trial.

## Related pages

- [Data quality and verification](../en/quality.html)
- [1-minute bars](../en/datasets/stock-1m.html)
- [FAQ](../en/faq.html)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
