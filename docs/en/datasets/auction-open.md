<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/auction-open.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/auction-open.md
> Data through: 2026-12-31 · Page generated: 2026-12-31 · Data version: v2.20261231.180040

[Home](../index.html) / [Datasets](index.html) / Opening call auction (2025–2026)

stock/auction_open/<YYYY>.parquet

# Opening call auction (2025–2026)

Opening call auction (2025–2026) covers 2025-01-16 to 2026-12-31: 2 files, 2,595,503 rows, 22.3 MB. Updated every trading day; free download, no registration.

The opening call-auction result of every Shanghai, Shenzhen and Beijing stock on every trading day: matched price, volume and turnover. It starts on 2025-01-16, is updated every trading day and comes as one file per year. The 2025 `09:30` minute bars also contain trades made just after the open, so use this table for auction research.

- **Files**: 2
- **Rows**: 2,595,503
- **Size**: 22.3 MB
- **Date range**: 2025-01-16 .. 2026-12-31
- **Updates**: Updated every trading day
- **File status**: 1 archived / 1 updating

Stocks suspended all day have no row. The Beijing exchange is missing 2025-09-08 and 2025-10-31.

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

The link already carries passcode D7f8; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `date` | `date32` | date | Trading date |
| `symbol` | `string` | — | 6-digit code + `.XSHG` / `.XSHE` / `.XBSE` |
| `price` | `double` | CNY | Auction price; empty if there was no auction trade |
| `volume` | `int64` | shares | Auction volume; 0 if there was no auction trade |
| `amount` | `double` | CNY | Auction turnover |
| `at_open_price` | `bool` | — | Whether turnover equals open price x volume; true for nearly all rows |

## Read example

```python
import polars as pl

auc = pl.read_parquet("stock/auction_open/2025.parquet")
day = (auc.filter(pl.col("date") == pl.date(2025, 5, 30))
          .sort("amount", descending=True))
print(day.head())
```

## Coverage by year

| Year | Files | Rows | Size | Date range |
| --- | --- | --- | --- | --- |
| 2025 | 1 | 1,259,593 | 10.8 MB | 2025-01-16 .. 2025-12-31 |
| 2026 | 1 | 1,335,910 | 11.5 MB | 2026-01-05 .. 2026-12-31 |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
