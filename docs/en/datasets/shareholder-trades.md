<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/datasets/shareholder-trades.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/datasets/shareholder-trades.md
> Data through: 2026-12-14 · Page generated: 2026-12-15 · Data version: v2.20261215.170508

[Home](../index.html) / [Datasets](index.html) / Shareholder increases and decreases

reference/shareholder_trades.parquet

# Shareholder increases and decreases

Shareholder increases and decreases covers 2010-01-04 to 2026-12-10: 1 file, 355,258 rows, 6.3 MB. Updated in batches; free download, no registration.

`reference/shareholder_trades.parquet` contains 355,258 shareholder increase/decrease filing details: holder name and type, direction, shares and ratio changed, post-trade holding and ratio, average price and total shares, everything needed to follow major holders and insiders.

- **Files**: 1
- **Rows**: 355,258
- **Size**: 6.3 MB
- **Date range**: 2010-01-04 .. 2026-12-10
- **Updates**: Updated in batches
- **File status**: 1 archived

**Free download**

Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.

[Free download · save to your drive](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

The link already carries passcode b9dp; it fills in automatically

## Columns and units

| Column | Type | Unit | Notes |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6-digit code + exchange suffix |
| `ann_date` | `date32` | date | Announcement date |
| `holder_name` | `string` | — | Holder name |
| `holder_type` | `string` | — | Holder type |
| `direction` | `string` | — | `increase` / `decrease` |
| `change_shares` | `double` | shares | Shares changed |
| `change_ratio` | `double` | % | Ratio changed |
| `after_shares` | `double` | shares | Holding after the change |
| `after_ratio` | `double` | % | Holding ratio after |
| `avg_price` | `double` | CNY | Average price, may be null |
| `total_shares` | `double` | shares | Total shares |

## Read example

```python
import polars as pl

tr = pl.read_parquet("reference/shareholder_trades.parquet")
one = tr.filter(pl.col("symbol") == "600000.XSHG").sort("ann_date")
print(one.tail())
```

## File and coverage

| Path | Rows | Size | File status |
| --- | --- | --- | --- |
| `reference/shareholder_trades.parquet` | 355,258 | 6.3 MB | archived |

[Back to all datasets](index.html)

## Related pages

- [Data quality and verification](../quality.html)
- [FAQ](../faq.html)
- [Level-2](../level2.html)

---

Machine-readable files: [catalog.json](../../catalog.json) · [llms.txt](../../llms.txt) · [llms-full.txt](../../llms-full.txt)
