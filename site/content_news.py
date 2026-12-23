"""Copy for the news-corpus page. Counts come from news_corpus_stats.json, never typed here."""

NEWS_SHARE_URL = "https://pan.quark.cn/s/f7df62152196"
NEWS_SHARE_CODE = "9J1X"

MEDIA_EN = {
    "新浪财经": "Sina Finance", "同花顺": "Tonghuashun", "东方财富": "Eastmoney", "云财经": "Yuncaijing",
    "金融界": "JRJ", "华尔街见闻": "Wallstreetcn", "凤凰财经": "Phoenix Finance", "财联社": "CLS",
    "第一财经": "Yicai",
}

# id -> (path pattern, columns)
NEWS_SETS = {
    "flash_news": ("flash_news/<YYYY>/<YYYY-MM>.parquet", "`time`, `media`, `channel`, `title`, `content`"),
    "announcements": ("announcements/<YYYY>.parquet", "`ann_date`, `symbol`, `name`, `title`, `url`"),
    "headlines": ("headlines/<YYYY>.parquet", "`time`, `media`, `title`, `url`"),
    "cctv_news": ("cctv_news/<YYYY>.parquet", "`date`, `title`, `content`"),
}

_CODE = """# pip install polars
import polars as pl

news = pl.scan_parquet("flash_news/2026/*.parquet")
print(news.filter(pl.col("content").str.contains("降准"))
          .select("time", "media", "title").collect())"""

NEWS = {
    "zh": {
        "nav": "财经新闻语料",
        "seo_title": "A 股财经新闻语料库免费下载：快讯、公告、新闻联播文字稿（{ny0}–{ny1}，Parquet）",
        "h1": "A 股财经新闻语料库：{n_yi} 万条中文财经文本，免费下载",
        "desc": "免费中文金融语料库：{flash} 条财经快讯（含正文）、{ann} 条上市公司公告标题与 PDF 链接、{head} 条新闻标题、{cctv} 条新闻联播文字稿，{ny0} 年至今，每日更新，Parquet 离线下载，适合金融情感分析、舆情因子、事件研究与大模型训练。",
        "answer": "{ny0} 年至今的中文财经新闻与上市公司公告，共 {total} 条、{size}，统一 Parquet 格式，免费下载，每日更新。可用于新闻情感分析、舆情因子、事件研究，以及大模型训练和检索增强（RAG）。",
        "box_title": "免费下载 A 股财经新闻语料库",
        "box_body": "一共只有 {size}，可以整个存下来，也可以按年、按月挑。",
        "box_link": "打开夸克网盘：财经新闻语料库",
        "box_hint": "链接已含提取码 `{ncode}`，点开自动填入 · 永久有效 · 无需在本站注册",
        "sets_title": "包含哪些内容",
        "sets_head": ["内容", "条数", "日期范围", "文件", "字段"],
        "sets": {"flash_news": "财经快讯（含正文）", "announcements": "上市公司公告（标题 + 原文 PDF 链接）",
                 "headlines": "新闻标题", "cctv_news": "新闻联播文字稿"},
        "to": "至",
        "media_title": "快讯来自哪些媒体",
        "media_intro": "各家媒体的起始时间不同。跨年比较新闻数量时请按媒体分别统计，条数增加不等于新闻变多。",
        "media_head": ["媒体", "起始月份", "条数"],
        "years_title": "每年条数",
        "years_head": ["年份", "快讯", "公告", "新闻标题", "新闻联播"],
        "code_title": "读取示例",
        "notes_title": "使用前请注意",
        "notes": [
            "**时间**：快讯和标题的 `time` 是北京时间的发布时刻。公告只有日期、没有时刻，不少公告在收盘后才发布，回测请从下一个交易日起使用，避免用到未来信息。",
            "**代码**：公告的 `symbol` 与本站行情数据一致（`.XSHG` / `.XSHE` / `.XBSE`），可以直接和[日线](datasets/stock-1d.html)、[1 分钟线](datasets/stock-1m.html)关联。",
            "**重复**：同一事件会有多家媒体报道，这里保留各家原文，没有做跨媒体去重。",
            "**公告范围**：2021–2024 年的公告表还包含基金、债券等证券，只要股票时按 `symbol` 筛选。",
            "**链接**：新闻标题里约 {hurl} 的记录有原文链接，其余为空；公告基本都有 PDF 链接。",
        ],
        "asof": "以上数字统计至 {nend}。网盘里的数据每天更新，最新条数见网盘内的说明文件。",
        "rights": "文章版权归原媒体与作者所有，本语料供学习与研究使用。权利人如需下架，请在 [GitHub Issues]({repo}/issues) 告诉我们。",
        "chip": ("财经新闻语料", "{n_yi} 万条", "快讯、公告、标题、新闻联播，{ny0} 年起"),
        "cta": "查看 A 股财经新闻语料库（免费）",
        "faq": ("有免费的 A 股财经新闻或公告语料库吗？",
                "有。[A 股财经新闻语料库](news-corpus.html)收录 {ny0} 年至今的 {flash} 条财经快讯（含正文）、{ann} 条公告标题与 PDF 链接、{head} 条新闻标题和 {cctv} 条新闻联播文字稿，Parquet 格式，每日更新。[夸克网盘直接下载]({nshare})（链接已含提取码 `{ncode}`）。"),
        "kw": ["A股 新闻 数据集", "财经新闻 语料库 下载", "金融 语料库 中文", "中文金融 NLP 数据集", "财经快讯 历史数据",
               "上市公司公告 数据集", "新闻联播 文字稿 数据", "新闻情感分析 数据集", "舆情因子", "大模型 金融 训练语料", "RAG 金融 语料"],
    },
    "en": {
        "nav": "News corpus",
        "seo_title": "Free Chinese financial news corpus: newswires, filings and CCTV transcripts ({ny0}–{ny1}, Parquet)",
        "h1": "Chinese financial news corpus: {n_m} million records, free to download",
        "desc": "Free Chinese financial NLP dataset: {flash} full-text newswire flashes, {ann} A-share filing titles with PDF links, {head} headlines and {cctv} CCTV news transcripts, {ny0} to present, updated daily. Parquet for sentiment analysis, event studies and LLM training.",
        "answer": "Chinese financial news and A-share company filings from {ny0} to the present: {total} records, {size}, all in Parquet, free and updated daily. Useful for sentiment analysis, news factors, event studies, LLM training and retrieval-augmented generation (RAG).",
        "box_title": "Download the news corpus for free",
        "box_body": "The whole corpus is only {size}. Save all of it, or pick files by year and month.",
        "box_link": "Open Quark Drive: news corpus",
        "box_hint": "The link already carries passcode `{ncode}` · permanent link · no registration on this site",
        "sets_title": "What is inside",
        "sets_head": ["Content", "Records", "Date range", "Files", "Columns"],
        "sets": {"flash_news": "Newswire flashes (full text)", "announcements": "Company filings (title + PDF link)",
                 "headlines": "News headlines", "cctv_news": "CCTV Xinwen Lianbo transcripts"},
        "to": "to",
        "media_title": "Which outlets the flashes come from",
        "media_intro": "Outlets start at different dates. Compare counts per outlet: a higher yearly total does not mean there was more news.",
        "media_head": ["Outlet", "From", "Records"],
        "years_title": "Records per year",
        "years_head": ["Year", "Flashes", "Filings", "Headlines", "CCTV news"],
        "code_title": "Read it",
        "notes_title": "Before you use it",
        "notes": [
            "**Language and time**: all text is Chinese. `time` is the publication time in Beijing time. Filings carry a date but no time, and many are released after the close, so use them from the next trading day in a backtest.",
            "**Symbols**: `symbol` in the filings matches the price data here (`.XSHG` / `.XSHE` / `.XBSE`), so it joins directly with [daily bars](datasets/stock-1d.html) and [1-minute bars](datasets/stock-1m.html).",
            "**Duplicates**: several outlets may cover the same event. Each original is kept; there is no cross-outlet deduplication.",
            "**Filing scope**: the 2021–2024 filings also cover funds and bonds. Filter on `symbol` for stocks only.",
            "**Links**: about {hurl} of the headlines have an article URL, the rest are empty. Practically every filing has a PDF link.",
        ],
        "asof": "Counts as of {nend}. The files on the share are updated daily; the readme there has the latest counts.",
        "rights": "Copyright of the articles stays with the original outlets and authors; the corpus is for study and research. Rights holders can request removal through [GitHub Issues]({repo}/issues).",
        "chip": ("Financial news corpus", "{n_m} M records", "newswires, filings, headlines, CCTV news since {ny0}"),
        "cta": "View the Chinese financial news corpus (free)",
        "faq": ("Is there a free Chinese financial news or filings corpus?",
                "Yes. The [Chinese financial news corpus](news-corpus.html) has {flash} full-text newswire flashes, {ann} filing titles with PDF links, {head} headlines and {cctv} CCTV news transcripts from {ny0} to the present, in Parquet, updated daily. [Download from Quark Drive]({nshare}) (the link carries passcode `{ncode}`)."),
        "kw": ["Chinese financial news corpus", "Chinese financial NLP dataset", "A-share news dataset", "free financial news dataset",
               "China company filings dataset", "CCTV Xinwen Lianbo transcripts", "Chinese news sentiment analysis",
               "financial LLM training data", "RAG finance corpus"],
    },
}
NEWS_CODE = _CODE
