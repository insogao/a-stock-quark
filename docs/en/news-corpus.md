<!-- markdown twin of https://insogao.github.io/a-stock-quark/en/news-corpus.html -->

> Markdown source of this page: https://insogao.github.io/a-stock-quark/en/news-corpus.md
> Data through: 2026-12-22 · Page generated: 2026-12-22 · Data version: v2.20261222.210026

[Home](index.html) / News corpus

# Chinese financial news corpus: 14.1 million records, free to download

Chinese financial news and A-share company filings from 2021 to the present: 14,103,090 records, 839.4 MB, all in Parquet, free and updated daily. Useful for sentiment analysis, news factors, event studies, LLM training and retrieval-augmented generation (RAG).

**Download the news corpus for free**

The whole corpus is only 839.4 MB. Save all of it, or pick files by year and month.

[Open Quark Drive: news corpus](https://pan.quark.cn/s/f7df62152196?pwd=9J1X)

The link already carries passcode `9J1X` · permanent link · no registration on this site

## What is inside

| Content | Records | Date range | Files | Columns |
| --- | --- | --- | --- | --- |
| Newswire flashes (full text) | 7,318,059 | 2021-01-01 to 2026-12-22 | `flash_news/<YYYY>/<YYYY-MM>.parquet` | `time`, `media`, `channel`, `title`, `content` |
| Company filings (title + PDF link) | 4,246,169 | 2021-01-01 to 2026-12-22 | `announcements/<YYYY>.parquet` | `ann_date`, `symbol`, `name`, `title`, `url` |
| News headlines | 2,507,093 | 2021-01-01 to 2026-12-22 | `headlines/<YYYY>.parquet` | `time`, `media`, `title`, `url` |
| CCTV Xinwen Lianbo transcripts | 31,769 | 2021-01-01 to 2026-12-22 | `cctv_news/<YYYY>.parquet` | `date`, `title`, `content` |

Counts as of 2026-12-22. The files on the share are updated daily; the readme there has the latest counts.

## Read it

```
# pip install polars
import polars as pl

news = pl.scan_parquet("flash_news/2026/*.parquet")
print(news.filter(pl.col("content").str.contains("降准"))
          .select("time", "media", "title").collect())
```

## Before you use it

- **Language and time**: all text is Chinese. `time` is the publication time in Beijing time. Filings carry a date but no time, and many are released after the close, so use them from the next trading day in a backtest.
- **Symbols**: `symbol` in the filings matches the price data here (`.XSHG` / `.XSHE` / `.XBSE`), so it joins directly with [daily bars](datasets/stock-1d.html) and [1-minute bars](datasets/stock-1m.html).
- **Duplicates**: several outlets may cover the same event. Each original is kept; there is no cross-outlet deduplication.
- **Filing scope**: the 2021–2024 filings also cover funds and bonds. Filter on `symbol` for stocks only.
- **Links**: about 3% of the headlines have an article URL, the rest are empty. Practically every filing has a PDF link.

## Which outlets the flashes come from

Outlets start at different dates. Compare counts per outlet: a higher yearly total does not mean there was more news.

| Outlet | From | Records |
| --- | --- | --- |
| Sina Finance (新浪财经) | 2021-01 | 2,649,482 |
| Tonghuashun (同花顺) | 2021-01 | 1,022,379 |
| JRJ (金融界) | 2024-03 | 974,043 |
| Eastmoney (东方财富) | 2021-01 | 965,064 |
| Yuncaijing (云财经) | 2021-01 | 573,915 |
| Wallstreetcn (华尔街见闻) | 2024-03 | 491,435 |
| Phoenix Finance (凤凰财经) | 2024-03 | 293,732 |
| Yicai (第一财经) | 2025-06 | 190,245 |
| CLS (财联社) | 2025-02 | 157,764 |

## Records per year

| Year | Flashes | Filings | Headlines | CCTV news |
| --- | --- | --- | --- | --- |
| 2026 | 1,962,340 | 584,652 | 709,275 | 5,261 |
| 2025 | 1,653,784 | 695,484 | 358,905 | 5,102 |
| 2024 | 1,475,876 | 762,361 | 343,464 | 5,173 |
| 2023 | 726,437 | 779,750 | 311,783 | 5,079 |
| 2022 | 778,180 | 747,845 | 429,230 | 5,329 |
| 2021 | 721,442 | 676,077 | 354,436 | 5,825 |

Copyright of the articles stays with the original outlets and authors; the corpus is for study and research. Rights holders can request removal through [GitHub Issues](https://github.com/insogao/a-stock-quark/issues).

---

Machine-readable files: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
