<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/level2.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/level2.md
> Data through: 2026-12-28 · Page generated: 2026-12-28 · Data version: v2.20261228.180438

[Home](index.html) / Level-2

Free · 10-level book + orders + trades

# Level-2 depth and ticks · Sep–Nov 2026 (3 months, free)

Free A-share Level-2 data for 59 trading days from September to November 2026: 10-level snapshots, order submissions and trades, with every trading day present. The CSV set covers stocks, ETFs and convertible bonds, and November also has a stocks Parquet set with unified columns.

**Download the Level-2 data for free**

September–November 2026: 10-level snapshots, order submissions and trades, in CSV and Parquet.

[Free download · save to your drive](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV)

The link already carries passcode dZqV; it fills in automatically

The order-book depth and every single order and trade that 1-minute bars cannot show. Checked value by value against independent snapshots on 2026-11-10: prices at the same timestamp match 100% and cumulative turnover matches 100%.

- **Months covered**: 2026-09 to 2026-11
- **Trading days**: 59 (none missing)
- **Contents**: 10-level snapshots · orders · trades
- **Formats**: CSV / Parquet
- **Price unit**: x10000 integers
- **Volume unit**: shares

## Formats and coverage

Pick either format:

| Format | Months | Universe | Layout |
| --- | --- | --- | --- |
| CSV full set | 2026-09 to 2026-11 | Stocks, ETFs, convertible bonds | One 7z archive per trading day; unpacked, three files per code: 10-level snapshots, orders, trades |
| Parquet set | 2026-11 | Stocks | Unified column names and types for direct scans |

## Coverage by month

| Month | Trading days | Status |
| --- | --- | --- |
| `2026-09` | 21 | complete |
| `2026-10` | 17 | complete |
| `2026-11` | 21 | complete |
| **Total** | **59** | complete |

## What is inside

Every code, every trading day, carries three record types:

| Record type | Contents |
| --- | --- |
| 10-level snapshot | Last price, volume and turnover; bid/ask levels 1–10 with price, size and order counts; cumulative bid/ask size and more |
| Order submission | Sequence, time, type, price and size for every order |
| Trade | Sequence, time, price, size and aggressor side (buy/sell) for every trade |

## Units and time convention

- Prices are stored as integers: price in CNY = field / 10000.
- Volume is in shares.
- 10 levels means bid 1–10 and ask 1–10, each with price, size and order count.
- To build minute bars, a snapshot at time t belongs to bar floor(t / 1m) + 1, matching the 241-bar convention of the main dataset.
- Tick tables keep exchange time and sequence as recorded, with no pre-aggregation or resampling.
- ETF `IOPV` is filled on some dates only and is 0 all day on the others; treat 0 as missing (money-market and some bond ETFs are 0 even on good dates). For the 8 ETFs a user checked, it is present on Oct 8, 15 and 30, and 0 on Sep 8, Sep 30, Nov 3 and Nov 26.
- The 2026-10-28 CSV archive lacks 30 of the 1,715 ETFs traded that day; no stocks are missing. Missing: 159516, 159629, 159633, 159845, 159915, 159918, 159920, 159923, 159928, 159930, 510050, 510300, 510310, 510330, 510500, 510580, 511380, 511820, 512100, 512500, 513120, 513310, 515880, 516720, 560010, 563360, 588000, 588080, 588170, 588200.
- On some dates Shanghai ETFs carry a `.SZ` suffix (e.g. 510300 on Nov 3); match on the 6-digit code.

## Independent cross-check

Sample check on 2026-11-10: independent snapshot and tick data was re-aggregated and compared value by value with this package and with the main dataset:

| Comparison | Sample | Result |
| --- | --- | --- |
| Price at the same timestamp | 116 codes | 100% equal |
| Cumulative turnover | 116 codes | 100% equal (within CNY 1) |
| Snapshot timestamps | 116 codes | 99.7% identical at the median |
| Snapshot-aggregated 1-minute close vs main 1-minute bars | 110 stocks | 99.97% exactly equal |
| Snapshot-aggregated 1-minute volume vs main 1-minute bars | 110 stocks | 99.85% within 100 shares |
| Trade-aggregated daily OHLC vs main daily bars | 110 stocks | 100% exactly equal |
| Trade-aggregated daily turnover vs main daily bars | 110 stocks | 100% equal (relative error about 1e-8) |

Use Level-2 together with the main dataset: the main set gives 1-minute and daily bars since 2011, and Level-2 adds order-book depth and tick detail.

## Related pages

- [A-share 1-minute bars](datasets/stock-1m.html)
- [Data quality and verification](quality.html)
- [FAQ](faq.html)

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
