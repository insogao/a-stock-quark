<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/index-1d.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/index-1d.md
> Data through: 2026-12-14 · Page generated: 2026-12-14 · Data version: v2.20261214.220511

[Home](../../en/index.html) / [Datasets](../../en/datasets/index.html) / Broad-market index daily bars (9 indices)

index/1d/<code>.parquet

# Broad-market index daily bars (9 indices)

Broad-market index daily bars (9 indices) at `index/1d/<code>.parquet` covers 2005-01-04 to 2026-12-11: 9 files, 39,356 rows, 2.2 MB. Free download from the v2 public share on Quark Drive (passcode b9dp); updated per release.

`index/1d/` provides daily bars for 9 broad indices, 39,356 rows in total: SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000 and CSI 2000. Each index is one file named with its code plus a `.SH` / `.SZ` / `.CSI` suffix (different from the `.XSHG` / `.XSHE` / `.XBSE` of the 1m/1d bars and reference tables, and from the `.SH`/`.SZ`/`.BJ` of `stock/adj_factor`; indices use a third form).

- **Files**: **9**
- **Rows**: **39,356**
- **Size**: **2.2 MB**
- **Date range**: **2005-01-04 .. 2026-12-11**
- **File state**: **9 sealed / 0 open**

**Download the data**

Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.

[Open the share link](https://pan.quark.cn/s/751796d2385a) Passcode **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `date` | `date32` | date | Trading date |
| `open` | `double` | index points | Opening level |
| `high` | `double` | index points | High level |
| `low` | `double` | index points | Low level |
| `close` | `double` | index points | Closing level |
| `volume` | `double` | shares | Volume in shares |
| `amount` | `double` | CNY | Turnover in CNY |

## Index coverage

| Dataset | Dataset | Rows | Date range | File state |
| --- | --- | --- | --- | --- |
| `000001.SH` | SSE Composite | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000300.SH` | CSI 300 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000688.SH` | STAR 50 | 1,682 | 2020-01-02 .. 2026-12-11 | sealed |
| `000852.SH` | CSI 1000 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000905.SH` | CSI 500 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `399001.SZ` | SZSE Component | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `399006.SZ` | ChiNext | 4,015 | 2010-06-01 .. 2026-12-11 | sealed |
| `399303.SZ` | CNI 2000 | 4,113 | 2010-01-04 .. 2026-12-11 | sealed |
| `932000.CSI` | CSI 2000 | 2,901 | 2015-01-05 .. 2026-12-11 | sealed |

## Known caveats

- These are index levels: `open/high/low/close` are index points, not CNY prices.
- For Shenzhen indices, `volume` / `amount` cover constituents only and are not whole-market totals.
- File suffixes are `.SH` / `.SZ` / `.CSI`, unlike the `.XSHG` / `.XSHE` / `.XBSE` of the 1m/1d bars and reference tables, and unlike the `.SH` / `.SZ` / `.BJ` of `stock/adj_factor`.
- Start dates differ by index, so shorter-history indices have materially fewer rows.

## Read example

```python
import polars as pl

idx = pl.read_parquet("index/1d/000300.SH.parquet")
print(idx.tail(5))
```

[Back to all datasets](../../en/datasets/index.html)

## Related pages

- [Data quality and verification](../../en/quality.html)
- [FAQ](../../en/faq.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
