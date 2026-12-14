<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/share-unlock.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/share-unlock.md
> Data through: 2026-12-10 · Page generated: 2026-12-14 · Data version: v2.20261214.005535

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Share unlock schedule (2010–2034)

reference/share_unlock_schedule/<YYYY>.parquet

# Share unlock schedule (2010–2034)

Share unlock schedule (2010–2034) at `reference/share_unlock_schedule/<YYYY>.parquet` covers 2010-01-04 to 2034-01-20: 25 files, 5,372,532 rows, 32.6 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`reference/share_unlock_schedule/` stores unlock details by unlock year: 25 files and 5,372,532 rows for 2010–2034. One row is one holder detail with announcement date, unlock date, shares and ratio, share type and holder name. Years from 2027 onwards are announced plans and may be revised by later filings.

- **Files**: **25**
- **Rows**: **5,372,532**
- **Size**: **32.6 MB**
- **Date range**: **2010-01-04 .. 2034-01-20**
- **File state**: **25 sealed / 0 open**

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
| 2010 | 1 | 38,582 | 276.5 KB | 2010-01-04 .. 2010-12-31 |
| 2011 | 1 | 15,773 | 206.2 KB | 2011-01-04 .. 2011-12-31 |
| 2012 | 1 | 10,680 | 159.2 KB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 9,149 | 145.8 KB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 7,645 | 126.4 KB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 9,800 | 164.9 KB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 12,159 | 200.9 KB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 17,448 | 263.9 KB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 21,802 | 336.2 KB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 79,727 | 515.3 KB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 455,290 | 1.6 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 645,355 | 4.2 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 899,139 | 6.0 MB | 2022-01-03 .. 2022-12-30 |
| 2023 | 1 | 1,041,147 | 6.9 MB | 2023-01-02 .. 2023-12-29 |
| 2024 | 1 | 903,386 | 5.4 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 577,542 | 2.2 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 479,870 | 2.8 MB | 2026-01-05 .. 2026-12-31 |
| 2027 | 1 | 143,427 | 851.2 KB | 2027-01-04 .. 2027-12-31 |
| 2028 | 1 | 2,707 | 53.4 KB | 2028-01-05 .. 2028-12-29 |
| 2029 | 1 | 1,580 | 34.3 KB | 2029-01-02 .. 2029-12-31 |
| 2030 | 1 | 250 | 10.4 KB | 2030-01-09 .. 2030-12-26 |
| 2031 | 1 | 25 | 5.4 KB | 2031-01-07 .. 2031-10-13 |
| 2032 | 1 | 25 | 5.4 KB | 2032-01-20 .. 2032-10-11 |
| 2033 | 1 | 23 | 5.2 KB | 2033-01-20 .. 2033-10-11 |
| 2034 | 1 | 1 | 4.7 KB | 2034-01-20 .. 2034-01-20 |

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
