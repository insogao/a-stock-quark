<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/index-1d.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/index-1d.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](../index.html) / [Datasets](index.html) / Broad-market index daily bars (9 indices)

index/1d/<code>.parquet

# Broad-market index daily bars (9 indices)

Broad-market index daily bars (9 indices) covers 2005-01-04 to 2026-12-22: 9 files, 39,419 rows, 2.2 MB. Updated in batches; free download, no registration.

Daily bars for SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000 and CSI 2000, one file per index, starting as early as 2005. File names use the familiar index codes (e.g. `000300.SH`, `399001.SZ`, `932000.CSI`), ready to serve as benchmarks next to the stock bars.

- **Files**: 9
- **Rows**: 39,419
- **Size**: 2.2 MB
- **Date range**: 2005-01-04 .. 2026-12-22
- **Updates**: Updated in batches
- **File status**: 9 updating

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `date` | `date32` | date | Trading date |
| `open` | `double` | index points | Opening level |
| `high` | `double` | index points | High level |
| `low` | `double` | index points | Low level |
| `close` | `double` | index points | Closing level |
| `volume` | `double` | shares | Volume in shares; constituents for Shenzhen indices |
| `amount` | `double` | CNY | Turnover in CNY; constituents for Shenzhen indices |

## Read example

```python
import polars as pl

idx = pl.read_parquet("index/1d/000300.SH.parquet")
print(idx.tail(5))
```

## Index coverage

| Index code | Index name | Rows | Date range | File status |
| --- | --- | --- | --- | --- |
| `000001.SH` | SSE Composite | 5,336 | 2005-01-04 .. 2026-12-22 | updating |
| `000300.SH` | CSI 300 | 5,336 | 2005-01-04 .. 2026-12-22 | updating |
| `000688.SH` | STAR 50 | 1,689 | 2020-01-02 .. 2026-12-22 | updating |
| `000852.SH` | CSI 1000 | 5,336 | 2005-01-04 .. 2026-12-22 | updating |
| `000905.SH` | CSI 500 | 5,336 | 2005-01-04 .. 2026-12-22 | updating |
| `399001.SZ` | SZSE Component | 5,336 | 2005-01-04 .. 2026-12-22 | updating |
| `399006.SZ` | ChiNext | 4,022 | 2010-06-01 .. 2026-12-22 | updating |
| `399303.SZ` | CNI 2000 | 4,120 | 2010-01-04 .. 2026-12-22 | updating |
| `932000.CSI` | CSI 2000 | 2,908 | 2015-01-05 .. 2026-12-22 | updating |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
