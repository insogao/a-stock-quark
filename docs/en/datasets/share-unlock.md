<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/share-unlock.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/share-unlock.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.200844

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Share unlock schedule (2010–2034)

reference/share_unlock_schedule/<YYYY>.parquet

# Share unlock schedule (2010–2034)

Share unlock schedule (2010–2034) at `reference/share_unlock_schedule/<YYYY>.parquet` covers 2005-08-19 to 2034-01-20: 50 files, 10,745,064 rows, 65.2 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/share_unlock_schedule/` stores unlock details by unlock year: 25 files and 5,372,532 rows for 2010–2034. One row is one holder detail with announcement date, unlock date, shares and ratio, share type and holder name. Years from 2027 onwards are announced plans and may be revised by later filings.

- **Files**: **50**
- **Rows**: **10,745,064**
- **Size**: **65.2 MB**
- **Date range**: **2005-08-19 .. 2034-01-20**
- **File state**: **50 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `ann_date` | `date32` | date | Announcement date, may be null |
| `unlock_date` | `date32` | date | Unlock date |
| `unlock_shares` | `double` | shares | Shares unlocking |
| `unlock_ratio` | `double` | % | Unlock ratio |
| `share_type` | `string` | — | Share type |
| `holder_name` | `string` | — | Holder name |

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2010 | 2 | 77,164 | 552.9 KB | 2005-11-23 .. 2010-12-31 |
| 2011 | 2 | 31,546 | 412.3 KB | 2005-12-08 .. 2012-04-20 |
| 2012 | 2 | 21,360 | 318.4 KB | 2006-01-05 .. 2013-04-09 |
| 2013 | 2 | 18,298 | 291.7 KB | 2006-02-10 .. 2013-12-31 |
| 2014 | 2 | 15,290 | 252.8 KB | 2006-01-11 .. 2014-12-31 |
| 2015 | 2 | 19,600 | 329.8 KB | 2005-08-19 .. 2016-04-14 |
| 2016 | 2 | 24,318 | 401.9 KB | 2006-01-05 .. 2017-02-28 |
| 2017 | 2 | 34,896 | 527.9 KB | 2006-01-12 .. 2017-12-29 |
| 2018 | 2 | 43,604 | 672.4 KB | 2005-12-28 .. 2018-12-28 |
| 2019 | 2 | 159,454 | 1.0 MB | 2006-02-10 .. 2019-12-31 |
| 2020 | 2 | 910,580 | 3.2 MB | 2007-04-26 .. 2020-12-31 |
| 2021 | 2 | 1,290,710 | 8.4 MB | 2013-07-19 .. 2021-12-31 |
| 2022 | 2 | 1,798,278 | 12.1 MB | 2016-09-22 .. 2022-12-30 |
| 2023 | 2 | 2,082,294 | 13.8 MB | 2018-03-27 .. 2023-12-29 |
| 2024 | 2 | 1,806,772 | 10.9 MB | 2016-11-15 .. 2024-12-31 |
| 2025 | 2 | 1,155,084 | 4.4 MB | 2020-04-25 .. 2025-12-31 |
| 2026 | 2 | 959,740 | 5.7 MB | 2016-09-29 .. 2026-12-31 |
| 2027 | 2 | 286,854 | 1.7 MB | 2021-08-18 .. 2027-12-31 |
| 2028 | 2 | 5,414 | 106.8 KB | 2022-01-19 .. 2028-12-29 |
| 2029 | 2 | 3,160 | 68.6 KB | 2021-08-18 .. 2029-12-31 |
| 2030 | 2 | 500 | 20.7 KB | 2025-01-22 .. 2030-12-26 |
| 2031 | 2 | 50 | 10.9 KB | 2024-03-15 .. 2031-10-13 |
| 2032 | 2 | 50 | 10.7 KB | 2024-03-15 .. 2032-10-11 |
| 2033 | 2 | 46 | 10.5 KB | 2024-03-15 .. 2033-10-11 |
| 2034 | 2 | 2 | 9.4 KB | 2025-01-22 .. 2034-01-20 |

## Known caveats

- **462,811 rows have a null `ann_date`** and are kept un-filled; a `ann_date <= t` point-in-time filter naturally drops them.
- An unlock event repeats shares and ratio on every holder row; deduplicate by `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` for event-level use.
- Years from 2027 are announced plans, not facts; to use the version visible at t, require both `unlock_date >= t` and `ann_date <= t`.
- `unlock_ratio` is a percentage and `unlock_shares` is in shares.

## Read example

```python
import polars as pl

unlock = pl.scan_parquet("reference/share_unlock_schedule/*.parquet")
one = (unlock.filter((pl.col("symbol") == "600000.XSHG")
                   & (pl.col("unlock_date") >= pl.date(2024, 1, 1)))
           .collect())
print(one.head())
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
