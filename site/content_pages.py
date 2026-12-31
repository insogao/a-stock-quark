"""Bilingual page copy for the static site.

Numbers never live here. Every count, size and date is a `{token}` that
build_site.py fills from manifest.json (see `global_tokens` there). Links use
`[label](url)`; bare URLs are linked automatically by `md_inline`.
"""

from __future__ import annotations

UI = {
    "zh": {
        "nav_home": "首页",
        "nav_datasets": "数据集",
        "nav_quality": "数据质量",
        "nav_faq": "常见问题",
        "nav_l2": "Level-2 逐笔",
        "nav_agents": "给 AI 助手",
        "lang_switch": "English",
        "skip": "跳到正文",
        "footer_note": "免费公开的 A 股行情与参考数据，无需注册。所有页面为静态 HTML，无跟踪器。",
        "footer_links": "GitHub 仓库",
        "gh_ask": "觉得有用，点个 Star，更多人能找到它。",
        "footer_issues": "反馈数据问题",
        "built": "页面生成于",
        "data_through": "数据更新至",
        "md_source": "本页 Markdown 原文",
        "md_machine": "机器可读文件",
        "manifest": "数据版本",
        "download_title": "免费下载",
        "download_body": "全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。",
        "download_link": "免费下载 · 一键保存到网盘",
        "download_hint": "链接已含提取码 {code}，点开自动填入",
        "l2_download_title": "免费下载 Level-2 数据",
        "l2_download_body": "2026 年 9–11 月，十档快照、逐笔委托与逐笔成交，CSV 与 Parquet 两种格式。",
        "l2_download_link": "免费下载 · 一键保存到网盘",
        "l2_download_hint": "链接已含提取码 {l2_code}，点开自动填入",
        "l2_formats": "格式与覆盖",
        "l2_contents": "数据内容",
        "l2_units": "单位与时间口径",
        "l2_months": "月度覆盖",
        "l2_check": "独立交叉核对",
        "l2_table_kind": "类型",
        "l2_table_desc": "内容",
        "l2_table_format": "格式",
        "l2_table_months": "月份",
        "l2_table_universe": "品种",
        "l2_table_layout": "结构",
        "l2_table_month": "月份",
        "l2_table_days": "交易日",
        "l2_table_status": "状态",
        "l2_check_head": ["比较项", "样本", "结果"],
        "quickstart_title": "3 行 Python 打开看看（只要 1 个日线文件）",
        "quickstart_note": "不用先下全部数据：在网盘里进入 `stock/1d/`，只下载 `2024.parquet`（{d2024_size}，全市场一整年日线），和代码放在同一个文件夹，`pip install pandas pyarrow` 后运行：",
        "trust_title": "为什么选这份数据",
        "datasets_title": "数据集",
        "datasets_body": "股票 1 分钟线、日线与复权因子每个交易日收盘后更新；指数与参考表批量更新，各表最新日期见下表。每个数据集页都有字段说明、分年覆盖和可直接运行的读取代码。",
        "datasets_answer": "共 {n} 个数据集：{n_market} 套行情 / 指数数据、{n_fund} 张基本面表与 {n_ref} 张参考表，合计 {files} 个文件、{gb} GB；1 分钟线与日线覆盖 {start} 至 {end}，免费下载，无需注册。",
        "coverage_title_short": "包含哪些数据",
        "coverage_body": "沪深北全市场 A 股（含已退市）的 1 分钟 K 线、日线与复权因子；{idx1d_n} 个宽基指数日线与 {idx1m_n} 个宽基指数 1 分钟线；证券主表、交易日历、涨跌停价、ST 区间、停牌、股本与市值、申万行业、筹码分布、限售解禁、股东增减持等 {n_ref} 张参考表；另有 2026 年 9–11 月 Level-2 十档与逐笔数据（含 ETF 与可转债）。",
        "datasets_link": "浏览全部 {n} 个数据集",
        "seo_note": "页面上的文件数、行数和日期范围都由文件清单自动生成，与网盘里的数据一致。",
        "filters": "筛选数据集（名称、路径、关键字）",
        "filter_count": "显示 {n} / {total} 个数据集",
        "scroll_hint": "← 左右滑动查看完整表格 →",
        "table_dataset": "数据集",
        "table_path": "路径",
        "table_range": "时间范围",
        "table_rows": "行数",
        "table_files": "文件数",
        "table_update": "更新频率",
        "table_detail": "详情",
        "files": "文件",
        "rows": "行数",
        "size": "容量",
        "range": "时间范围",
        "update": "更新频率",
        "state": "文件状态",
        "state_words": {"sealed": "已归档", "open": "更新中"},
        "schema_title": "字段与单位",
        "coverage_title": "分年覆盖",
        "coverage_index": "指数覆盖",
        "coverage_file": "文件与覆盖",
        "example_title": "读取示例",
        "table_col": "列",
        "table_type": "类型",
        "table_unit": "单位",
        "table_note": "说明",
        "table_year": "年份",
        "table_files_n": "文件数",
        "table_rows_n": "行数",
        "table_size": "容量",
        "table_dates": "日期范围",
        "index_code": "指数代码",
        "index_name": "指数名称",
        "related": "相关页面",
        "related_quality": "数据质量与校验",
        "related_faq": "常见问题",
        "related_1m": "A 股 1 分钟 K 线",
        "no_range": "—（映射表）",
        "back_index": "返回数据集总览",
        "home": "首页",
    },
    "en": {
        "nav_home": "Home",
        "nav_datasets": "Datasets",
        "nav_quality": "Data quality",
        "nav_faq": "FAQ",
        "nav_l2": "Level-2",
        "nav_agents": "For AI agents",
        "lang_switch": "中文",
        "skip": "Skip to content",
        "footer_note": "Free, public A-share market and reference data, no registration. Every page is static HTML with no trackers.",
        "footer_links": "GitHub repository",
        "gh_ask": "Useful? A star helps others find it.",
        "footer_issues": "Report a data issue",
        "built": "Page generated",
        "data_through": "Data through",
        "md_source": "Markdown source of this page",
        "md_machine": "Machine-readable files",
        "manifest": "Data version",
        "download_title": "Free download",
        "download_body": "Everything is on a public Quark Drive share: free, no registration. Files are split by year and month, so you take only what you need.",
        "download_link": "Free download · save to your drive",
        "download_hint": "The link already carries passcode {code}; it fills in automatically",
        "l2_download_title": "Download the Level-2 data for free",
        "l2_download_body": "September–November 2026: 10-level snapshots, order submissions and trades, in CSV and Parquet.",
        "l2_download_link": "Free download · save to your drive",
        "l2_download_hint": "The link already carries passcode {l2_code}; it fills in automatically",
        "l2_formats": "Formats and coverage",
        "l2_contents": "What is inside",
        "l2_units": "Units and time convention",
        "l2_months": "Coverage by month",
        "l2_check": "Independent cross-check",
        "l2_table_kind": "Record type",
        "l2_table_desc": "Contents",
        "l2_table_format": "Format",
        "l2_table_months": "Months",
        "l2_table_universe": "Universe",
        "l2_table_layout": "Layout",
        "l2_table_month": "Month",
        "l2_table_days": "Trading days",
        "l2_table_status": "Status",
        "l2_check_head": ["Comparison", "Sample", "Result"],
        "quickstart_title": "Open it with 3 lines of Python (one daily file is enough)",
        "quickstart_note": "No need to download everything first: open `stock/1d/` on the share, download only `2024.parquet` ({d2024_size}, a full year of daily bars for the whole market), put it next to your script, run `pip install pandas pyarrow`, then:",
        "trust_title": "Why this dataset",
        "datasets_title": "Datasets",
        "datasets_body": "Stock 1-minute bars, daily bars and adjustment factors are updated after every trading close; index and reference tables are updated in batches, with each table's latest date shown below. Every dataset page has column notes, yearly coverage and runnable read code.",
        "datasets_answer": "{n} datasets: {n_market} quote / index sets, {n_fund} fundamental tables and {n_ref} reference tables, {files} files and {gb} GB in total, with 1-minute and daily bars from {start} to {end}. Free download, no registration.",
        "coverage_title_short": "What is included",
        "coverage_body": "1-minute bars, daily bars and adjustment factors for every Shanghai, Shenzhen and Beijing A-share, delisted names included; daily bars for {idx1d_n} broad indices and 1-minute bars for {idx1m_n}; {n_ref} reference tables covering the securities master, trading calendar, price limits, ST intervals, suspensions, share capital and market value, Shenwan industries, chip distribution, unlock schedules and shareholder trades; plus Level-2 10-level and tick data for September–November 2026 (ETFs and convertible bonds included).",
        "datasets_link": "Browse all {n} datasets",
        "seo_note": "File counts, row counts and date ranges on these pages are generated from the file manifest and match the data on the share.",
        "filters": "Filter datasets (name, path, keyword)",
        "filter_count": "Showing {n} / {total} datasets",
        "scroll_hint": "← swipe to see the full table →",
        "table_dataset": "Dataset",
        "table_path": "Path",
        "table_range": "Date range",
        "table_rows": "Rows",
        "table_files": "Files",
        "table_update": "Updates",
        "table_detail": "Detail",
        "files": "Files",
        "rows": "Rows",
        "size": "Size",
        "range": "Date range",
        "update": "Updates",
        "state": "File status",
        "state_words": {"sealed": "archived", "open": "updating"},
        "schema_title": "Columns and units",
        "coverage_title": "Coverage by year",
        "coverage_index": "Index coverage",
        "coverage_file": "File and coverage",
        "example_title": "Read example",
        "table_col": "Column",
        "table_type": "Type",
        "table_unit": "Unit",
        "table_note": "Notes",
        "table_year": "Year",
        "table_files_n": "Files",
        "table_rows_n": "Rows",
        "table_size": "Size",
        "table_dates": "Date range",
        "index_code": "Index code",
        "index_name": "Index name",
        "related": "Related pages",
        "related_quality": "Data quality and verification",
        "related_faq": "FAQ",
        "related_1m": "A-share 1-minute bars",
        "no_range": "— (mapping table)",
        "back_index": "Back to all datasets",
        "home": "Home",
    },
}

HOME = {
    "zh": {
        "h1": "A 股全市场 1 分钟 K 线与日线，{start_year} 年至今，免费下载",
        "seo_title": "免费 A 股量化数据集：{start_year} 年至今分钟线、历史 PE/PB、财报与 Level-2 逐笔数据",
        "desc": "免费下载沪深北全市场 A 股历史数据（含退市股票）：{start_year} 年至今 1 分钟线与日线、每日 PE/PB/PS、按公告日对齐的财务报表、业绩预告与分红、复权因子和宽基指数，另附 Level-2 十档盘口与逐笔数据。Parquet 格式，支持 Python、Polars、DuckDB，免注册，每个交易日更新。",
        "kicker": "免费 · 无需注册 · 每个交易日更新 · 最新交易日 {end}",
        "answer": "沪深北全市场 {sec_count} 只 A 股（含已退市）的 1 分钟 K 线、日线、复权因子、宽基指数和 {n_ref} 张参考表，{start_year} 年起每天 241 根完整分钟线，统一 Parquet 格式，每个交易日收盘后更新，每个文件都附 SHA256 校验码。",
        "hero_hint": "链接已含提取码 {code}，点开自动填入 · 本站无需注册 · 按年按月拆分，想要哪部分下哪部分",
        "stats": [
            ("时间跨度", "{start_year}–{end_year}", "{start} 至 {end}"),
            ("覆盖股票", "{sec_count} 只", "沪深北全市场，含已退市"),
            ("数据总量", "{gb} GB", "{files} 个文件，单个均小于 48 MB"),
            ("总记录数", "{rows_yi} 亿行", "{rows} 行"),
            ("数据集", "{n} 个", "{n_market} 套行情 / 指数 + {n_fund} 张基本面表 + {n_ref} 张参考表"),
            ("更新频率", "每交易日", "收盘后自动追加当天数据"),
        ],
        "trust": [
            "**全市场，含退市。** {sec_count} 只 A 股，已退市的公司一个不少，并配齐上市 / 退市日、ST 区间、停牌和涨跌停价，回测股票池避开幸存者偏差。",
            "**完整的 1 分钟线。** {start_year} 年至今，每个交易日 241 根：`09:30` 开盘集合竞价那根，到 `15:00` 收盘那根，一根不少。",
            "**逐文件校验。** 文件清单 `manifest.json` 记录每个文件的大小、行数、日期范围和 SHA256，下载后逐个核对，确认文件完整无误。",
            "**与独立来源对照一致。** 110 只股票与独立逐笔数据重新聚合后逐值比对：日线开高低收 100% 一致，1 分钟收盘价 99.97% 完全相同。",
            "**每日更新。** 每个交易日收盘后追加当天数据；已归档的历史文件不再改动，日常同步只需补下变化的几个文件。",
            "**按需下载。** 全部拆成 48 MB 以内的小文件（最大 {max_mb}），在网盘里按年、按月挑着下，下载快、同步省事。",
        ],
        "quickstart": """import pandas as pd

df = pd.read_parquet("2024.parquet")
print(df[df["symbol"] == "600000.XSHG"].head())""",
        "chips_title": "数据构成",
        "chips": [
            ("1 分钟 K 线", "{m1_rows} 行", "{start_year} 年起，每天 241 根，按月拆分"),
            ("日线", "{d1_rows} 行", "一年一个文件，与分钟线同一套 8 列"),
            ("复权因子", "{adj_rows} 条除权记录", "前复权、后复权都能算"),
            ("宽基指数", "{idx1d_n} 个日线 · {idx1m_n} 个分钟线", "上证、沪深300、中证500、中证1000、科创50、创业板指等"),
            ("基本面", "{n_fund} 张", "财报、每日 PE/PB/PS、业绩预告、快报、分红，标明回测可用日"),
            ("参考表", "{n_ref} 张 / {ref_files} 个文件", "主表、日历、涨跌停、ST、股本、行业、筹码、解禁、增减持"),
            ("Level-2 高频与逐笔", "2026 年 9–11 月", "十档盘口快照、逐笔 tick 委托/成交（CSV 含 ETF 与可转债）"),
        ],
        "cta_quality": "看看校验方法与对照结果",
        "cta_faq": "常见问题",
        "cta_l2": "查看 Level-2 十档与逐笔数据（3 个月，免费）",
        "kw": ["A股 1分钟K线", "A股 历史 PE PB 数据", "A股 历史估值 数据", "A股 财务报表 数据集", "A股 1分钟 数据 免费 下载 parquet", "A股 历史行情 下载",
               "A股 分钟级 分时数据", "A股 高频数据", "tick 逐笔数据", "十档盘口",
               "A股 量化 数据集", "免积分 无需 API Key", "离线下载",
               "沪深300 中证500 中证1000 科创50 创业板", "ETF Level-2 逐笔",
               "全市场 日线 含退市", "复权因子", "涨跌停价",
               "申万行业", "筹码分布", "限售解禁", "股东增减持", "Level-2 十档盘口 逐笔"],
    },
    "en": {
        "h1": "Every China A-share, 1-minute and daily bars since {start_year}, free to download",
        "seo_title": "Free China A-share dataset: 1-minute bars since {start_year}, historical PE/PB, point-in-time financials & Level-2 ticks",
        "desc": "Free full-market China A-share data incl. delisted stocks: 1-minute and daily bars since {start_year}, daily PE/PB/PS, point-in-time financial statements, earnings guidance, dividends, adjustment factors and indices, plus Level-2 order book and ticks. Parquet for Python, Polars and DuckDB, no registration, updated every trading day.",
        "kicker": "Free · no registration · updated every trading day · latest {end}",
        "answer": "1-minute bars, daily bars, adjustment factors, broad indices and {n_ref} reference tables for all {sec_count} Shanghai, Shenzhen and Beijing A-shares, delisted names included. A complete 241 bars per day since {start_year}, all in Parquet, updated after every trading close, with a SHA256 for every file.",
        "hero_hint": "The link already carries passcode {code} · no registration on this site · split by year and month, take only what you need",
        "stats": [
            ("Date span", "{start_year}–{end_year}", "{start} to {end}"),
            ("Stocks", "{sec_count}", "whole market, delisted included"),
            ("Total size", "{gb} GB", "{files} files, each under 48 MB"),
            ("Total rows", "{rows_bn} bn", "{rows} rows"),
            ("Datasets", "{n}", "{n_market} quote / index sets + {n_fund} fundamental + {n_ref} reference tables"),
            ("Updates", "Every trading day", "new data appended after the close"),
        ],
        "trust": [
            "**The whole market, delisted names included.** {sec_count} A-shares with listing and delisting dates, ST intervals, suspensions and price limits, so a backtest universe avoids survivorship bias.",
            "**Complete 1-minute history.** Since {start_year}, 241 bars every trading day, from the `09:30` opening call-auction bar to the `15:00` closing bar.",
            "**Per-file verification.** The file manifest `manifest.json` lists size, rows, date range and SHA256 for every file, so each download can be checked byte for byte.",
            "**Matches an independent source.** For 110 stocks, independently aggregated tick data was compared value by value: daily open/high/low/close match 100% and 1-minute closes match 99.97% exactly.",
            "**Updated every trading day.** New data is appended after each close; archived history files never change, so a daily sync only fetches the few files that moved.",
            "**Download only what you need.** Every file is under 48 MB (largest {max_mb}), split by year and month, so you can pick exactly the slice you want.",
        ],
        "quickstart": """import pandas as pd

df = pd.read_parquet("2024.parquet")
print(df[df["symbol"] == "600000.XSHG"].head())""",
        "chips_title": "What is inside",
        "chips": [
            ("1-minute bars", "{m1_rows} rows", "since {start_year}, 241 bars a day, split by month"),
            ("Daily bars", "{d1_rows} rows", "one file per year, same 8 columns as the minute bars"),
            ("Adjustment factors", "{adj_rows} ex-date records", "for forward and backward adjusted prices"),
            ("Broad indices", "{idx1d_n} daily · {idx1m_n} 1-minute", "SSE Composite, CSI 300, CSI 500, CSI 1000, STAR 50, ChiNext"),
            ("Fundamentals", "{n_fund} tables", "statements, daily PE/PB/PS, guidance, preliminary earnings, dividends, point-in-time"),
            ("Reference tables", "{n_ref} tables / {ref_files} files", "master, calendar, limits, ST, capital, industry, chips, unlocks, trades"),
            ("Level-2 order book & ticks", "Sep–Nov 2026", "10-level snapshots, orders & ticks (CSV incl. ETF & convertible bonds)"),
        ],
        "cta_quality": "See the verification method and results",
        "cta_faq": "FAQ",
        "cta_l2": "View the Level-2 depth and tick data (3 months, free)",
        "kw": ["free China A-share 1-minute data download", "China A-share fundamental data", "point-in-time financial data China", "China A-share historical data parquet",
               "China A-share high-frequency data", "China A-share tick data", "10-level order book",
               "offline download no API key", "CSI 300 CSI 500 CSI 1000 STAR 50 ChiNext",
               "China ETF Level-2 tick CSV", "free China quant dataset",
               "A-share daily OHLCV", "A-share adjustment factors",
               "China A-share Level-2 tick data", "no registration stock dataset"],
    },
}

QUALITY = {
    "zh": {
        "seo_title": "A 股行情数据质量：逐文件 SHA256 校验与独立逐笔对照结果",
        "desc": "这份 A 股行情库如何校验：逐文件 SHA256、独立逐笔数据对照（日线开高低收 100% 一致）、分钟线与日线内部核对、时间戳口径。",
        "h1": "数据质量与校验",
        "lede": "数据好不好，用数字说话：每个文件都有 SHA256 校验码，关键字段用独立的逐笔数据重新聚合后逐值对照。下面的结果都可以自己复算。",
        "answer": "全部 {files} 个文件逐一登记 SHA256、行数与日期范围；与独立逐笔数据对照，110 只股票的日线开高低收与成交额 100% 一致，1 分钟收盘价 99.97% 完全相同。",
        "sections": {
            "hash": "1. 逐文件校验",
            "hash_body": "网盘根目录的文件清单 `manifest.json` 为每个文件登记大小、行数、起止日期、状态和 SHA256。下载后先比大小、再算 SHA256，就能确认文件完整无误。已归档的历史文件不再追加，如有更正会同步更新清单；更新中的文件（如当月分钟线、当年日线）每个交易日追加新数据，清单同步刷新。",
            "qa": "2. 与独立逐笔数据对照",
            "qa_body": "2026-11-10 随机抽取 110 只股票，用独立的逐笔成交与快照重新聚合出 1 分钟线和日线，再与本库逐值比较：",
            "internal": "3. 分钟线与日线互相核对",
            "internal_body": "同一交易日的 1 分钟线与日线在全市场范围内互相核对，开盘价与成交量高度吻合：",
            "ts": "4. 时间戳口径",
            "ts_body": "1 分钟 `ts` 是 K 线的**结束**时刻：`09:30` 是开盘集合竞价那根，`09:31` 那根覆盖 09:30:00–09:30:59，之后依此类推到 `15:00`，全天 241 根。独立核对同样验证了这一口径：时刻 t 的快照归入第 `floor(t / 1m) + 1` 根。日线 `ts` 是当日 00:00（UTC）的毫秒值。",
            "tips": "5. 分钟线使用提示",
            "changelog": "6. 更新记录",
        },
        "tips_items": [
            "**开盘集合竞价量**：2026 年起，`09:30` 这根就是纯集合竞价，可以直接使用。2025 年及以前，部分股票的这一根还包含开盘后最初一小段成交（深市 2021 年 4 月起较多，沪市较少），不建议当作纯竞价量；2025 年 1 月 16 日起请用[开盘集合竞价表](datasets/auction-open.html)。开盘价和全天合计不受影响。",
            "**科创板成交量**：2021 年 4 月至 2025 年，分钟成交量逐根按手向下取整，全天合计会比日线少约 0.5%；成交额一致。需要精确的全天成交量时，请用日线。",
            "**上交所收盘价**：2018 年 8 月 20 日以前，日线收盘价按当时规则取加权均价，分钟线最后一根取最后一笔成交价，两者可能略有差异。",
            "**B 股**：早年没有分钟线，日线也不完整，研究请以 A 股为主。",
        ],
        "qa_table_head": ["比较项", "样本", "结果"],
        "qa_rows": [
            ["日线开高低收", "110 只股票", "100% 完全相等"],
            ["日线成交额", "110 只股票", "100% 相等（相对误差约 1e-8）"],
            ["日线成交量", "110 只股票", "100% 差异不超过 49 股"],
            ["1 分钟收盘价", "110 只股票", "99.97% 完全相等"],
            ["1 分钟成交量", "110 只股票", "99.85% 差异在 100 股以内"],
        ],
        "internal_head": ["比较项", "范围", "结果"],
        "internal_rows": [
            ["当日第一根 1 分钟开盘价 vs 日线开盘价", "全市场", "98.0% 一致"],
            ["1 分钟成交量合计 vs 日线成交量", "全市场", "中位相对差 0.002%，99.86% 的股票日在 2% 以内"],
        ],
        "changelog_items": [
            ("2026-12-09", "首个公开版本。"),
            ("2026-12-12", "目录调整为按年、按月拆分的小文件，逐文件大小核对 0 缺失、0 不符。"),
            ("2026-12-27", "新增基本面数据：财报（保留修订）、每日 PE / PB / PS / 股息率、业绩预告、业绩快报与分红送转。"),
            ("2026-12-14", "新增筹码分布、限售解禁、股东增减持三张参考表，以及宽基指数 1 分钟线。"),
            ("2026-12-15", "网站改版：分享链接自动带提取码，页面数字全部由文件清单生成。"),
        ],
        "state_note": "当前数据版本",
        "kw": ["A股 数据质量 校验", "逐文件 SHA256 校验", "独立逐笔数据 对照",
               "A股 分钟线 时间戳 口径", "行情数据 准确性 验证"],
    },
    "en": {
        "seo_title": "China A-share data quality: per-file SHA256 and independent tick cross-checks",
        "desc": "How this A-share dataset is verified: per-file SHA256, an independent tick cross-check (daily OHLC 100% equal), minute-versus-daily consistency and the timestamp convention.",
        "h1": "Data quality and verification",
        "lede": "Numbers, not adjectives: every file has a SHA256, and key fields were re-aggregated from independent tick data and compared value by value. Everything below can be recomputed.",
        "answer": "All {files} files are registered with a SHA256, row count and date range. Against independent tick data, 110 stocks show a 100% match on daily open/high/low/close and turnover, and a 99.97% exact match on 1-minute closes.",
        "sections": {
            "hash": "1. Per-file verification",
            "hash_body": "The file manifest `manifest.json` at the share root lists size, rows, start and end date, status and SHA256 for every file. Compare the size, then the SHA256, and you know the file is intact. Archived history files are no longer appended to, and any correction is reflected in the manifest; updating files (the current month of minute bars, the current year of daily bars and so on) gain new data every trading day and the manifest is refreshed with them.",
            "qa": "2. Independent tick cross-check",
            "qa_body": "On 2026-11-10, 110 stocks were sampled. Independent tick trades and snapshots were aggregated into 1-minute and daily bars and compared value by value with this dataset:",
            "internal": "3. Minute versus daily consistency",
            "internal_body": "1-minute and daily bars for the same trading day are checked against each other across the whole market:",
            "ts": "4. Timestamp convention",
            "ts_body": "The 1-minute `ts` is the bar's **end** time: `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. The independent check confirms it: a snapshot at time t belongs to bar `floor(t / 1m) + 1`. The daily `ts` is 00:00 UTC of that date in milliseconds.",
            "tips": "5. Minute-bar usage tips",
            "changelog": "6. Change log",
        },
        "tips_items": [
            "**Opening-auction volume**: from 2026 the `09:30` bar is the pure call auction and can be used directly. Through 2025, for some stocks this bar also includes the first moments of continuous trading (more common in Shenzhen from April 2021, less so in Shanghai), so do not treat it as pure auction volume; from 2025-01-16 use the [opening call auction table](datasets/auction-open.html). The open price and full-day totals are unaffected.",
            "**STAR Market volume**: from April 2021 through 2025, each minute's volume is rounded down to whole lots, so the daily sum is about 0.5% below the daily bar; turnover matches. Use the daily bars when you need exact full-day volume.",
            "**Shanghai closing price**: before 20 August 2018 the daily close is the weighted average price under the rules of the time, while the last minute bar shows the last trade, so the two can differ slightly.",
            "**B shares**: early years have no minute bars and incomplete daily bars; the dataset is built for A-share research.",
        ],
        "qa_table_head": ["Comparison", "Sample", "Result"],
        "qa_rows": [
            ["Daily open/high/low/close", "110 stocks", "100% exactly equal"],
            ["Daily turnover", "110 stocks", "100% equal (relative error about 1e-8)"],
            ["Daily volume", "110 stocks", "100% within 49 shares"],
            ["1-minute close", "110 stocks", "99.97% exactly equal"],
            ["1-minute volume", "110 stocks", "99.85% within 100 shares"],
        ],
        "internal_head": ["Comparison", "Scope", "Result"],
        "internal_rows": [
            ["First 1-minute open vs daily open", "Whole market", "98.0% match"],
            ["Summed 1-minute volume vs daily volume", "Whole market", "0.002% median relative gap; 99.86% of stock-days within 2%"],
        ],
        "changelog_items": [
            ("2026-12-09", "First public release."),
            ("2026-12-12", "Layout moved to small files split by year and month; per-file size check found 0 missing and 0 mismatched files."),
            ("2026-12-27", "Added fundamentals: statements with revisions kept, daily PE / PB / PS / dividend yield, pre-announcements, preliminary earnings and dividends."),
            ("2026-12-14", "Added chip distribution, unlock schedule and shareholder-trade tables, plus 1-minute bars for broad indices."),
            ("2026-12-15", "Site refresh: share links carry the passcode and every number on the pages comes from the file manifest."),
        ],
        "state_note": "Current data version",
        "kw": ["China A-share data quality verification", "per-file SHA256 manifest check",
               "independent tick bar cross-check", "A-share 1-minute timestamp convention",
               "Parquet market data integrity"],
    },
}

FAQ = {
    "zh": {
        "seo_title": "常见问题：A 股免费行情下载、复权计算、参考表与数据校验",
        "desc": "关于这份免费 A 股数据集的常见问题：全市场日线与分钟线下载、宽基指数、涨跌停与 ST、申万行业、市值、筹码分布、限售解禁、股东增减持、北交所代码映射、复权计算、Polars/DuckDB 读取与 SHA256 校验。",
        "h1": "常见问题",
        "lede": "下载、打开和使用的短答案；字段细节在各数据集页，校验结果在数据质量页。",
        "answer": "速答：免费、无需注册、每个交易日更新；1 分钟线与日线覆盖 {start} 至 {end}，共 {files} 个文件 / {gb} GB，含 {n_ref} 张参考表与宽基指数，可以只下需要的部分；1 分钟 `ts` 是 K 线结束时刻。",
        "kw": ["A股 免费 历史数据 常见问题", "A股 1分钟 数据 免费 下载 parquet", "A股 复权因子 怎么算",
               "含退市股票 无幸存者偏差", "A股 涨跌停价 ST 交易日历 下载", "申万行业 市值 筹码分布 限售解禁",
               "北交所 代码映射", "Polars DuckDB 读取 A股 Parquet"],
        "items": [
            ("只想要日线或最近两年的数据，可以只下一部分吗？",
             "可以，而且推荐这样做。打开[夸克网盘分享]({share_full})，进入 `stock/1d/` 勾选需要的年份即可，例如 2024 年全市场日线只有 {d2024_size}。分钟线在 `stock/1m/<年份>/` 下按月拆分，同样可以只挑几个月。"),
            ("这份免费 A 股量化数据集一共包含哪些数据？",
             "共 {n} 个数据集（{files} 个 Parquet 文件、{gb} GB），覆盖 {start} 至 {end}，免费下载、无需注册：沪深北全市场（含退市）股票 1 分钟 K 线与日线、复权因子、{idx1d_n} 个宽基指数日线与 {idx1m_n} 个宽基指数 1 分钟线，以及 {n_ref} 张参考表（证券主表、交易日历、涨跌停价、ST 区间、停牌、简称变更、每日股本与市值、按公告时点股本变更、申万行业 2014/2021、筹码分布、限售解禁、股东增减持、北交所代码映射与分钟线缺口分类）；另附 2026 年 9–11 月 Level-2 十档与逐笔数据。详见[数据集总览](datasets/index.html)。"),
            ("Parquet 是什么？能转成 Excel / CSV 吗？",
             "Parquet 是数据分析常用的压缩表格格式，比 CSV 小得多、读得更快。Python 一行就能打开：`pd.read_parquet(\"2024.parquet\")`；想用 Excel 看，再加一行 `.to_csv(\"2024.csv\", index=False)` 即可。DuckDB、Polars 也能直接读。"),
            ("怎么用 Polars、DuckDB、PyArrow 或 pandas 高效读取几十 GB 的 A 股 Parquet 行情？",
             "所有文件均控制在 48 MB 以内且按 `(symbol, ts)` 排序，推荐按需惰性扫描：`pl.scan_parquet(\"stock/1m/2024/*.parquet\").filter(pl.col(\"symbol\") == \"600000.XSHG\").collect()`，只把目标股票读进内存；DuckDB 可直接 `SELECT * FROM read_parquet('stock/1d/*.parquet')`，PyArrow 支持 `pyarrow.dataset` 过滤下推。时间戳 `ts` 用 `Asia/Shanghai` 转换即得北京时间，各[数据集详情页](datasets/index.html)都附有可直接运行的读取代码。"),
            ("哪里可以免费下载 A 股 1 分钟历史数据？",
             "就在这里：[夸克网盘公开分享]({share_full})（链接已含提取码 `{code}`，点开自动填入），无需注册。1 分钟线放在 `stock/1m/<年份>/`，覆盖 {start} 至 {end}，共 {m1_rows} 行。"),
            ("有 Parquet 格式的 A 股分钟线吗？",
             "有。1 分钟线和日线都是 Parquet，表格列完全一致（共 8 列：`ts, symbol, open, high, low, close, volume, amount`），同一段代码可以直接读取，Polars、PyArrow、DuckDB 都能一次扫描整个目录。"),
            ("真的完全免费吗？",
             "是。数据免费公开，本站无需注册、不收集邮箱。网站是纯静态页面，没有分析脚本和跟踪器。"),
            ("多久更新一次？",
             "股票 1 分钟线、日线与复权因子每个交易日收盘后更新；指数与参考表批量更新。每张表的最新日期写在[数据集总览](datasets/index.html)里。"),
            ("下载后怎么确认文件完整？数据准确度有没有验证过？",
             "两重验证：第一，网盘根目录的 `manifest.json` 登记了全部 {files} 个文件的大小和 SHA256，下载后先比大小、再比 SHA256 即可确认完整无损（[给 AI 助手的说明](ai-agents.html)提供现成校验脚本）；第二，抽样 110 只股票用独立逐笔数据重新聚合后逐值比对，日线开高低收与成交额 100% 一致，1 分钟收盘价 99.97% 完全相同。完整核对表见[数据质量页](quality.html)。"),
            ("1 分钟 K 线的 `ts` 是开始还是结束时刻？每天多少根？",
             "结束时刻，每个交易日 241 根。`09:30` 是开盘集合竞价那根，`09:31` 那根覆盖 09:30:00–09:30:59，依此类推到 `15:00`。这一口径已用独立逐笔数据核对。"),
            ("复权价怎么算？",
             "复权因子按除权除息事件记录，读取全部年份后，按股票和日期向前匹配最近一次除权记录（backward asof），再计算：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。因子文件的代码后缀是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，无行情对应，映射时丢弃），用 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE` 映射到行情的 `.XSHG` / `.XSHE` / `.XBSE`；[复权因子页](datasets/adj-factor.html)有可直接运行的完整代码。"),
            ("包含退市股票吗？回测能避免幸存者偏差吗？",
             "包含，可完整避开幸存者偏差。证券主表 `reference/securities_master.parquet` 收录沪深北全市场 {sec_count} 只 A 股（含所有已退市公司），给出 `list_date` / `delist_date`、板块和退市原因；配合 `st_history.parquet`、`suspensions.parquet` 与 `price_limits/`，回测股票池能精确还原每个历史交易日真实可交易的全市场。详见[证券主表页](datasets/securities-master.html)。"),
            ("包含沪深 300、中证 1000、上证指数、创业板指等宽基指数历史数据吗？",
             "包含。提供 {idx1d_n} 个宽基指数日线（上证指数、沪深 300、科创 50、中证 1000、中证 500、深证成指、创业板指、国证 2000、中证 2000，见[指数日线页](datasets/index-1d.html)）和 {idx1m_n} 个宽基指数 1 分钟线（上证指数、沪深 300、科创 50、中证 1000、深证成指、创业板指，见[指数 1 分钟线页](datasets/index-1m.html)），指数分钟线与个股分钟线采用同一套 8 列结构。"),
            ("有没有 A 股历史涨跌停价、ST / *ST 区间和交易日历？",
             "都有，全部为 Parquet 格式：`reference/price_limits/` 提供逐日涨停价、跌停价、比例及封板标记（见[涨跌停价页](datasets/price-limits.html)）；`reference/st_history.parquet` 提供历年 ST / *ST 区间与公告日（见[ST 状态区间页](datasets/st-history.html)）；`reference/trade_calendar.parquet` 覆盖 {cal_start} 至 {cal_end} 共 {cal_rows} 个开市日，含前后开市日及未来休市安排（见[交易日历页](datasets/trade-calendar.html)）。"),
            ("包含申万行业分类（2014 / 2021 版）和每日总市值、流通市值、换手率数据吗？",
             "包含。申万行业同时提供[2014 版](datasets/sw-member-2014.html)（`sw_member_2014.parquet`）与[2021 版](datasets/sw-member-2021.html)（`sw_member_2021.parquet`）一至三级行业及纳入/移出日期；市值与股本提供按年拆分的[每日股本与市值](datasets/share-capital-daily.html)（总股本、流通股本、自由流通股本、总市值、流通市值、自由流通换手率），以及带 `ann_date` / `available_date` 的[按公告时点股本变更表](datasets/share-capital.html)（回测防未来函数）。"),
            ("有筹码分布、限售解禁时间表和股东增减持数据吗？",
             "都有：`reference/chip_distribution_daily/` 提供逐日 5/15/50/85/95 分位成本、加权平均成本与获利比例（见[筹码分布页](datasets/chip-distribution.html)）；`reference/share_unlock_schedule/` 提供按解禁日分年的持有人明细，含已公告的未来解禁计划（见[限售解禁页](datasets/share-unlock.html)）；`reference/shareholder_trades.parquet` 提供大股东与高管增减持公告明细（见[股东增减持页](datasets/shareholder-trades.html)）。带 `ann_date` 的表用 `ann_date <= t` 即可防未来函数。"),
            ("支持北交所（BSE）股票以及旧代码（83/87）到 920 新代码的映射吗？",
             "完整支持。行情与参考表全部包含北交所股票（后缀 `.XBSE`，现行代码 `920xxx.XBSE`）；`reference/bse_code_map.parquet` 提供 {bse_rows} 对旧代码到 `920xxx` 的对照与切换日（见[北交所旧代码映射页](datasets/bse-code-map.html)），证券主表的 `pre_bse_cutoff_date` 可清晰区分原精选层阶段与北交所阶段。"),
            ("停牌日怎么识别？",
             "2026-09 及以前，全天停牌的股票以 241 根零成交平盘 K 线表示；2026-10 起，停牌日记录在 `reference/suspensions.parquet`，分钟线缺口的分类记录在 `reference/stock_1m_gaps.parquet`。"),
            ("股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE` 是什么？",
             "分别是上交所、深交所、北交所。复权因子文件用 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，无行情对应），映射关系 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE`；指数文件名用 `.SH` / `.SZ` / `.CSI`。"),
            ("A 股 Level-2 十档与逐笔数据在哪里下载？",
             "[Level-2 数据分享]({l2_share_full})（链接已含提取码 `{l2_code}`）：2026 年 9–11 月共 59 个交易日，十档快照、逐笔委托与逐笔成交，CSV 版含 ETF 与可转债，11 月另有股票 Parquet 版。详见 [Level-2 页面](level2.html)。"),
            ("怎么每天自动增量同步？有给 Claude Code 等 AI 助手的下载说明吗？",
             "有。仓库自带跨平台增量同步脚本 `sync_datahub.py`，每个交易日重跑同一条命令，只下载新增和更新的文件并自动校验 SHA256。把仓库链接或[给 AI 助手](ai-agents.html)发给 Claude Code / Codex / OpenCode 等本地 AI 助手，一句话就能完成按需同步与校验。"),
            ("发现数据问题去哪里反馈？",
             "请在 [GitHub Issues]({repo}/issues) 提交，写清文件路径、股票代码和日期。"),
            ("以前保存过旧版（v1）链接怎么办？",
             "旧版目录已在 2026-12-10 停止更新。请改用本站的链接重新保存，新版每个交易日更新；不要把新旧两套目录混在一起使用。"),
        ],
    },
    "en": {
        "seo_title": "China A-share dataset FAQ: free download, reference tables, adjusted prices and verification",
        "desc": "Answers about this free China A-share dataset: downloading 1-minute and daily bars, broad indices, price limits, ST history, Shenwan industries, market cap, chip distribution, share unlocks, BSE codes, adjusted prices, Polars/DuckDB loading and SHA256 verification.",
        "h1": "Frequently asked questions",
        "lede": "Short answers on downloading, opening and using the data; column detail lives on the dataset pages and verification on the data-quality page.",
        "answer": "Quick answers: free, no registration, updated every trading day; 1-minute and daily bars cover {start} to {end}, {files} files and {gb} GB in total including {n_ref} reference tables and broad indices, and you can download just the part you need; the 1-minute `ts` is the bar END time.",
        "kw": ["China A-share dataset FAQ", "free China A-share 1-minute data download",
               "China stock historical data parquet", "survivorship-bias-free China A-shares",
               "A-share adjustment factors Python", "CSI 300 Shenwan industry price limits parquet",
               "Polars DuckDB China stock data", "SHA256 verified quant dataset"],
        "items": [
            ("I only need daily bars or the last two years. Can I download just that?",
             "Yes, and that is the recommended way. Open the [Quark Drive share]({share_full}), go to `stock/1d/` and tick the years you want; a full year of market-wide daily bars for 2024 is only {d2024_size}. Minute bars live under `stock/1m/<year>/`, split by month, so you can pick single months too."),
            ("What is included in this free China A-share quantitative backtest dataset?",
             "{n} datasets ({files} Parquet files, {gb} GB) covering {start} to {end}, free with no registration: full-market Shanghai, Shenzhen, and Beijing A-share 1-minute and daily OHLCV bars (delisted stocks included), ex-dividend adjustment factors, {idx1d_n} broad-market index daily series and {idx1m_n} index 1-minute series, plus {n_ref} reference tables (securities master, trading calendar, daily price limits, ST/*ST intervals, suspensions, name history, daily market cap & share capital, point-in-time share capital changes, Shenwan 2014 & 2021 industry classifications, chip distribution, share unlock schedules, shareholder trades, BSE legacy code map, and minute-gap classifications), plus free Sep–Nov 2026 Level-2 order-book and tick data. See the [dataset index](datasets/index.html)."),
            ("What is Parquet? Can I convert it to Excel / CSV?",
             "Parquet is a compressed table format used across data analysis: much smaller than CSV and faster to read. One line of Python opens it: `pd.read_parquet(\"2024.parquet\")`; add `.to_csv(\"2024.csv\", index=False)` to get a CSV for Excel. DuckDB and Polars read it directly too."),
            ("How do I query large China A-share Parquet folders efficiently with Polars, DuckDB, PyArrow, or pandas?",
             "Every file is kept under 48 MB and sorted by `(symbol, ts)`, ideal for lazy scanning and predicate pushdown: in Polars use `pl.scan_parquet(\"stock/1m/2024/*.parquet\").filter(pl.col(\"symbol\") == \"600000.XSHG\").collect()` to load only the symbols you need; DuckDB queries folders directly via `SELECT * FROM read_parquet('stock/1d/*.parquet')`, and PyArrow supports `pyarrow.dataset` filtering. Convert `ts` to `Asia/Shanghai` for Beijing Time; runnable examples are on every [dataset page](datasets/index.html)."),
            ("Where can I download free A-share 1-minute historical data?",
             "Right here: the [public Quark Drive share]({share_full}) (the link carries passcode `{code}`), no registration. Minute bars are under `stock/1m/<year>/` and cover {start} to {end}, {m1_rows} rows in total."),
            ("Is there free China A-share minute data in Parquet?",
             "Yes. 1-minute and daily bars are both Parquet with the same 8 columns (`ts, symbol, open, high, low, close, volume, amount`), so one loader reads both, and Polars, PyArrow and DuckDB can scan a whole directory at once."),
            ("Is it really free?",
             "Yes. The data is free and public; this site needs no registration and collects no email. The site is static HTML with no analytics or trackers."),
            ("How often is it updated?",
             "Stock 1-minute bars, daily bars and adjustment factors are updated after every trading close; index and reference tables are updated in batches. Each table's latest date is shown in the [dataset index](datasets/index.html)."),
            ("How do I check a download is complete, and how is data accuracy verified?",
             "Two layers of verification: first, `manifest.json` at the share root records exact byte size and SHA256 for all {files} files so every download can be checked byte for byte (ready-made code is on the [AI agent page](ai-agents.html)); second, an independent tick-level re-aggregation across 110 stocks confirmed a 100% match on daily OHLC and turnover and a 99.97% exact match on 1-minute closes. Full tables are on the [data quality page](quality.html)."),
            ("Is the 1-minute `ts` the start or the end of the bar, and how many bars per day?",
             "The end, with 241 bars per trading day. `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`. An independent tick aggregation confirms the rule."),
            ("How are adjusted prices computed?",
             "Adjustment factors are recorded per ex-rights / ex-dividend event. Read every year's file, match each bar to the latest factor at or before its date (a backward asof join by symbol), then compute: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar match, dropped when mapping), mapped to the bar suffixes `.XSHG` / `.XSHE` / `.XBSE` via `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE`; the [adjustment factor page](datasets/adj-factor.html) has complete runnable code."),
            ("Does it include delisted stocks to avoid survivorship bias?",
             "Yes — the universe is survivorship-bias-free across Shanghai, Shenzhen, and Beijing A-shares. `reference/securities_master.parquet` lists all {sec_count} A-shares including every delisted company with `list_date`, `delist_date`, board, and delisting reason; paired with `st_history.parquet`, `suspensions.parquet`, and `price_limits/`, backtests reconstruct the exact historical tradable universe. See the [securities master page](datasets/securities-master.html)."),
            ("Does the dataset include China broad-market indices like CSI 300, CSI 1000, SSE Composite, and ChiNext?",
             "Yes. It provides {idx1d_n} broad-market index daily series (SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000, CSI 2000; see [index daily bars](datasets/index-1d.html)) and {idx1m_n} index 1-minute series (SSE Composite, CSI 300, STAR 50, CSI 1000, SZSE Component, ChiNext; see [index 1-minute bars](datasets/index-1m.html)), using the exact same 8 columns as stock 1-minute bars."),
            ("Are daily price limits (limit-up / limit-down), ST/*ST history, and a trading calendar included?",
             "Yes, all in Parquet: `reference/price_limits/` provides daily limit-up and limit-down prices, rates, and limit-hit flags (see [daily price limits](datasets/price-limits.html)); `reference/st_history.parquet` provides historical ST/*ST intervals with announcement dates (see [ST status intervals](datasets/st-history.html)); and `reference/trade_calendar.parquet` lists all {cal_rows} open days from {cal_start} to {cal_end} including previous/next open days and published future holidays (see [trading calendar](datasets/trade-calendar.html))."),
            ("Does it include Shenwan industry classifications (2014 / 2021) and daily market cap, float shares, and turnover?",
             "Yes. Both Shenwan [2014 edition](datasets/sw-member-2014.html) (`sw_member_2014.parquet`) and [2021 edition](datasets/sw-member-2021.html) (`sw_member_2021.parquet`) provide level-1 through level-3 industry codes, names, and membership dates. For size and liquidity factors, [daily share capital and market value](datasets/share-capital-daily.html) gives daily total/float/free-float shares, total/float market cap, and free-float turnover, while [share-capital change events](datasets/share-capital.html) adds point-in-time `ann_date` / `available_date` columns."),
            ("Are chip distribution, restricted share unlock schedules, and shareholder/insider trades included?",
             "Yes: `reference/chip_distribution_daily/` provides daily 5/15/50/85/95 cost percentiles, weighted average cost, and winner rate (see [chip distribution](datasets/chip-distribution.html)); `reference/share_unlock_schedule/` provides holder-level unlock schedules by unlock year including announced future unlocks (see [share unlock schedule](datasets/share-unlock.html)); and `reference/shareholder_trades.parquet` records major shareholder and insider increase/decrease filings (see [shareholder trades](datasets/shareholder-trades.html)). Filter with `ann_date <= t` for point-in-time backtesting."),
            ("Does it cover Beijing Stock Exchange (BSE) stocks and legacy-to-920xxx code mapping?",
             "Yes. Beijing Stock Exchange stocks (`.XBSE`, current `920xxx.XBSE` codes) are included across bars and reference tables; `reference/bse_code_map.parquet` maps {bse_rows} legacy codes to current `920xxx` codes with switch dates (see [BSE legacy code map](datasets/bse-code-map.html)), and `pre_bse_cutoff_date` in the securities master cleanly separates the former select-tier phase."),
            ("How are suspension days represented?",
             "Up to 2026-09, a stock suspended all day carries 241 zero-volume flat bars; from 2026-10, suspension days are listed in `reference/suspensions.parquet` and minute-bar gaps are classified in `reference/stock_1m_gaps.parquet`."),
            ("What do the suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?",
             "Shanghai, Shenzhen and Beijing exchanges. Adjustment-factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar match), mapped `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE`, and index file names use `.SH` / `.SZ` / `.CSI`."),
            ("Where can I download A-share Level-2 depth and tick data?",
             "From the [Level-2 share]({l2_share_full}) (the link carries passcode `{l2_code}`): 59 trading days from September to November 2026 with 10-level snapshots, order submissions and trades; the CSV set includes ETFs and convertible bonds, and November also has a stocks Parquet set. See the [Level-2 page](level2.html)."),
            ("How do I automate daily incremental sync, and are there instructions for AI coding agents?",
             "Run the bundled cross-platform script `sync_datahub.py` after each trading close — it downloads only new or updated files and verifies SHA256 automatically. You can also hand the repo URL or [For AI agents](ai-agents.html) to Claude Code, Codex, or OpenCode for one-prompt selective download, verification, and loading."),
            ("Where do I report a data issue?",
             "Open an issue on [GitHub Issues]({repo}/issues) with the file path, symbol and date."),
            ("I saved the old (v1) link before. What now?",
             "The old directory stopped updating on 2026-12-10. Save the link on this site instead, which is updated every trading day, and keep the two directories separate."),
        ],
    },
}

L2 = {
    "zh": {
        "h1": "Level-2 十档与逐笔 · 2026 年 9–11 月（3 个月，免费）",
        "seo_title": "A 股 Level-2 十档盘口与逐笔数据免费下载（2026 年 9–11 月，CSV / Parquet）",
        "desc": "免费下载 A 股 Level-2 数据：2026 年 9–11 月共 59 个交易日、无缺失，十档快照、逐笔委托与逐笔成交；CSV 版含股票、ETF 与可转债，11 月另有股票 Parquet 版。",
        "badge": "免费 · 十档盘口 + 逐笔委托 + 逐笔成交",
        "answer": "免费提供 2026 年 9 月至 11 月共 59 个交易日的 A 股 Level-2 数据：十档快照、逐笔委托、逐笔成交，交易日完整无缺失；CSV 版覆盖股票、ETF 与可转债，11 月另有列名统一的股票 Parquet 版。",
        "lede": "1 分钟线看不到的盘口深度、每一笔委托和成交，这里都有。数据用 2026-11-10 的独立快照逐值核对：同一时刻价格 100% 相等，累计成交额 100% 相等。",
        "facts": [
            ("覆盖月份", "2026-09 至 2026-11"),
            ("交易日", "59（无缺失）"),
            ("数据内容", "十档快照 · 逐笔委托 · 逐笔成交"),
            ("格式", "CSV / Parquet"),
            ("价格单位", "×10000 整数"),
            ("数量单位", "股"),
        ],
        "formats_intro": "两种格式任选：",
        "formats": [
            ["CSV 完整版", "2026-09 至 2026-11", "股票、ETF、可转债",
             "每个交易日一个 7z 压缩包，解压后每个代码三个文件：十档快照、逐笔委托、逐笔成交"],
            ["Parquet 版", "2026-11", "股票",
             "列名与类型统一，适合直接扫描"],
        ],
        "contents_intro": "每个交易日、每个代码都包含三类记录：",
        "contents": [
            ["十档快照", "最新价、成交量与成交额；申买 / 申卖各 10 档的价格、数量与委托笔数；累计委买 / 委卖量等"],
            ["逐笔委托", "每笔委托的序号、时间、类型、价格与数量"],
            ["逐笔成交", "每笔成交的序号、时间、价格、数量与主动方向（买 / 卖）"],
        ],
        "units": [
            "价格以整数存储：实际价格（元）= 字段值 ÷ 10000。",
            "数量单位为股。",
            "十档 = 申买 1–10 档与申卖 1–10 档，各档带价格、数量与委托笔数。",
            "自行聚合分钟线时，时刻 t 的快照归入第 floor(t / 1m) + 1 根，与常规数据包每天 241 根的口径一致。",
            "逐笔表保留交易所原始时间与序号，未做预聚合或重采样。",
            "ETF 的 `IOPV` 只有部分日期有值，其余日期全天为 0，请当作缺失处理（货币 ETF 和部分债券 ETF 在有值的日期也是 0）。用户核对过的 8 只 ETF：10 月 8、15、30 日有值，9 月 8、30 日和 11 月 3、26 日全天为 0。",
            "2026-10-28 的 CSV 包缺 30 只 ETF（当天有成交的共 1,715 只），股票不缺。缺的是：159516、159629、159633、159845、159915、159918、159920、159923、159928、159930、510050、510300、510310、510330、510500、510580、511380、511820、512100、512500、513120、513310、515880、516720、560010、563360、588000、588080、588170、588200。",
            "部分日期里沪市 ETF 的后缀写成了 `.SZ`（如 11 月 3 日的 510300），匹配时请只用前 6 位代码。",
        ],
        "months": [
            ["2026-09", "21", "完整"],
            ["2026-10", "17", "完整"],
            ["2026-11", "21", "完整"],
        ],
        "months_total": ["合计", "59", "完整"],
        "check_intro": "2026-11-10 抽样核对：用独立的快照与逐笔数据重新聚合后，与本数据和常规数据包逐值比较：",
        "check_rows": [
            ["同一时刻的价格", "116 个代码", "100% 相等"],
            ["累计成交额", "116 个代码", "100% 相等（误差 ≤ 1 元）"],
            ["快照时间戳", "116 个代码", "中位 99.7% 相同"],
            ["快照聚合 1 分钟收盘价 vs 常规 1 分钟线", "110 只股票", "99.97% 完全相等"],
            ["快照聚合 1 分钟成交量 vs 常规 1 分钟线", "110 只股票", "99.85% 差异在 100 股以内"],
            ["逐笔聚合日线开高低收 vs 常规日线", "110 只股票", "100% 完全相等"],
            ["逐笔聚合日线成交额 vs 常规日线", "110 只股票", "100% 相等（相对误差约 1e-8）"],
        ],
        "closing": "Level-2 与常规数据包搭配使用：常规包提供 {start_year} 年至今的 1 分钟线和日线，Level-2 补上盘口深度与逐笔明细。",
        "kw": ["A股 Level-2 数据", "十档 盘口 数据 下载", "逐笔成交 逐笔委托 parquet",
               "A股 高频 数据 免费", "Level-2 快照 CSV"],
    },
    "en": {
        "h1": "Level-2 depth and ticks · Sep–Nov 2026 (3 months, free)",
        "seo_title": "Free China A-share Level-2 data: 10-level snapshots, orders and trades (Sep–Nov 2026)",
        "desc": "Free China A-share Level-2 data for September–November 2026: 59 trading days with none missing, 10-level snapshots, order submissions and trades; CSV with stocks, ETFs and convertible bonds, plus a stocks Parquet set for November.",
        "badge": "Free · 10-level book + orders + trades",
        "answer": "Free A-share Level-2 data for 59 trading days from September to November 2026: 10-level snapshots, order submissions and trades, with every trading day present. The CSV set covers stocks, ETFs and convertible bonds, and November also has a stocks Parquet set with unified columns.",
        "lede": "The order-book depth and every single order and trade that 1-minute bars cannot show. Checked value by value against independent snapshots on 2026-11-10: prices at the same timestamp match 100% and cumulative turnover matches 100%.",
        "facts": [
            ("Months covered", "2026-09 to 2026-11"),
            ("Trading days", "59 (none missing)"),
            ("Contents", "10-level snapshots · orders · trades"),
            ("Formats", "CSV / Parquet"),
            ("Price unit", "x10000 integers"),
            ("Volume unit", "shares"),
        ],
        "formats_intro": "Pick either format:",
        "formats": [
            ["CSV full set", "2026-09 to 2026-11", "Stocks, ETFs, convertible bonds",
             "One 7z archive per trading day; unpacked, three files per code: 10-level snapshots, orders, trades"],
            ["Parquet set", "2026-11", "Stocks",
             "Unified column names and types for direct scans"],
        ],
        "contents_intro": "Every code, every trading day, carries three record types:",
        "contents": [
            ["10-level snapshot", "Last price, volume and turnover; bid/ask levels 1–10 with price, size and order counts; cumulative bid/ask size and more"],
            ["Order submission", "Sequence, time, type, price and size for every order"],
            ["Trade", "Sequence, time, price, size and aggressor side (buy/sell) for every trade"],
        ],
        "units": [
            "Prices are stored as integers: price in CNY = field / 10000.",
            "Volume is in shares.",
            "10 levels means bid 1–10 and ask 1–10, each with price, size and order count.",
            "To build minute bars, a snapshot at time t belongs to bar floor(t / 1m) + 1, matching the 241-bar convention of the main dataset.",
            "Tick tables keep exchange time and sequence as recorded, with no pre-aggregation or resampling.",
            "ETF `IOPV` is filled on some dates only and is 0 all day on the others; treat 0 as missing (money-market and some bond ETFs are 0 even on good dates). For the 8 ETFs a user checked, it is present on Oct 8, 15 and 30, and 0 on Sep 8, Sep 30, Nov 3 and Nov 26.",
            "The 2026-10-28 CSV archive lacks 30 of the 1,715 ETFs traded that day; no stocks are missing. Missing: 159516, 159629, 159633, 159845, 159915, 159918, 159920, 159923, 159928, 159930, 510050, 510300, 510310, 510330, 510500, 510580, 511380, 511820, 512100, 512500, 513120, 513310, 515880, 516720, 560010, 563360, 588000, 588080, 588170, 588200.",
            "On some dates Shanghai ETFs carry a `.SZ` suffix (e.g. 510300 on Nov 3); match on the 6-digit code.",
        ],
        "months": [
            ["2026-09", "21", "complete"],
            ["2026-10", "17", "complete"],
            ["2026-11", "21", "complete"],
        ],
        "months_total": ["Total", "59", "complete"],
        "check_intro": "Sample check on 2026-11-10: independent snapshot and tick data was re-aggregated and compared value by value with this package and with the main dataset:",
        "check_rows": [
            ["Price at the same timestamp", "116 codes", "100% equal"],
            ["Cumulative turnover", "116 codes", "100% equal (within CNY 1)"],
            ["Snapshot timestamps", "116 codes", "99.7% identical at the median"],
            ["Snapshot-aggregated 1-minute close vs main 1-minute bars", "110 stocks", "99.97% exactly equal"],
            ["Snapshot-aggregated 1-minute volume vs main 1-minute bars", "110 stocks", "99.85% within 100 shares"],
            ["Trade-aggregated daily OHLC vs main daily bars", "110 stocks", "100% exactly equal"],
            ["Trade-aggregated daily turnover vs main daily bars", "110 stocks", "100% equal (relative error about 1e-8)"],
        ],
        "closing": "Use Level-2 together with the main dataset: the main set gives 1-minute and daily bars since {start_year}, and Level-2 adds order-book depth and tick detail.",
        "kw": ["China A-share Level-2 data", "10-level order book download",
               "tick trades and orders parquet", "A-share high-frequency data free", "Level-2 snapshot CSV"],
    },
}

_VERIFY_CODE = """import hashlib, json, pathlib

root = pathlib.Path("./a-stock-data")
man = json.loads((root / "manifest.json").read_text(encoding="utf-8"))

def sha256(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

bad = []
for e in man["files"]:
    p = root / e["path"]
    if not p.exists():
        continue  # not in the chosen scope
    if p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])"""

_SETUP_CODE = """git clone https://github.com/insogao/a-stock-quark.git
cd a-stock-quark
python --version   # 3.9+
node --version     # the drive skill's CLI runs on Node.js"""

_SYNC_CODE = """# chosen scope: daily bars + adjustment factors + trading calendar
python sync_datahub.py \\
  --cli "<path/to/quark-drive.cjs>" \\
  --share-url "{share_full}" \\
  --local-dir "./a-stock-data" \\
  --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet

# fundamentals only: replace the last line with
#   --prefix fundamental/
# statements + daily valuation only:
#   --prefix fundamental/financials_pit/ --prefix fundamental/valuation_daily/

# everything: run the same command without any --prefix"""

_LOAD_CODE = {
    "zh": """import pandas as pd

# 一年日线
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# 一个月分钟线（每个月按体积拆成若干个 part 文件）
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# 参考表
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")""",
    "en": """import pandas as pd

# One year of daily bars
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# One month of minute bars (each month is split into a few part files by size)
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# A reference table
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")""",
}

_LOAD2_CODE = """import pyarrow.dataset as ds

d = ds.dataset("a-stock-data/stock/1m/2024", format="parquet")
t = d.to_table(filter=ds.field("symbol") == "600000.XSHG")
df = t.to_pandas()"""

# Copy for the "instructions for AI agents" page. Every directive is imperative so
# an agent can execute it without reading the rest of the site.
AI_AGENTS = {
    "zh": {
        "seo_title": "给 AI 助手的下载说明：A 股 Parquet 行情的准备、选择、下载、校验与读取",
        "desc": "AI 助手可直接执行的 A 股 Parquet 数据获取步骤：克隆仓库、安装官方网盘 Skill 并登录、先选范围再下载、SHA256 校验，以及 pandas / pyarrow 读取代码。",
        "h1": "给 AI 助手的下载说明",
        "answer": "本页是一份可执行说明：准备环境并登录网盘 Skill，先按任务选好下载范围，再用仓库自带的同步脚本下载并逐个校验 SHA256，最后用 pandas 或 pyarrow 读取。数据覆盖 {start} 至 {end}，共 {files} 个文件 / {gb} GB，单个文件都小于 48 MB。",
        "lede": "面向 AI 助手。按顺序执行，每一步都能独立验证；上一步成功后再继续。",
        "steps": [
            {
                "h": "0. 开始前记住三个口径",
                "p": [
                    "1 分钟 `ts` 是 K 线的**结束**时刻：`09:30` 是开盘集合竞价那根，全天 241 根。",
                    "行情与参考表的代码后缀是 `.XSHG` / `.XSHE` / `.XBSE`；复权因子是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`），对齐前先映射；指数文件名用 `.SH` / `.SZ` / `.CSI`。",
                    "先按任务确定下载范围（第 2 步），全部数据共 {gb} GB，多数任务只需要其中一部分。",
                ],
                "code": None,
            },
            {
                "h": "1. 准备环境",
                "p": [
                    "克隆本仓库，拿到同步脚本 `sync_datahub.py`；确认本机有 Python 3.9+ 和 Node.js：",
                    "从 https://github.com/quark-clouddrive/quarkclouddrive_offical 安装夸克网盘官方 Skill，记下它的命令行入口 `quark-drive.cjs` 的路径（不确定时在 Skill 安装目录下搜索这个文件名）。",
                    "调用该 Skill 的 `login`，把生成的授权链接或二维码交给用户扫码；完成后用 `get-user-info` 确认登录成功。再请用户指定本地保存目录（下文记为 `./a-stock-data`）。",
                ],
                "code": _SETUP_CODE,
            },
            {
                "h": "2. 先选好要下载的范围",
                "p": [
                    "按任务从下表选择路径前缀；每个前缀对应同步脚本的一个 `--prefix` 参数。需要精确清单时，可先读网盘根目录 `manifest.json` 的 `files[].path`。",
                ],
                "code": None,
                "table": True,
            },
            {
                "h": "3. 执行下载",
                "p": [
                    "运行同步脚本。`--share-url` 用带提取码的链接即可（脚本会自动解析 `?pwd=`）；脚本只下载新增或变化的文件，先写临时文件、校验 SHA256 通过后再替换，失败自动重试。日常更新重跑同一条命令即可。",
                ],
                "code": _SYNC_CODE,
            },
            {
                "h": "4. 校验每个文件",
                "p": [
                    "下载后用 `manifest.json` 再核对一遍大小与 SHA256。清单里 `state` 为 `sealed` 的文件已归档、内容固定；为 `open` 的文件当期仍在追加。校验不一致时等 1–2 分钟，重新拉取 `manifest.json` 与该文件后重试。",
                ],
                "code": _VERIFY_CODE,
            },
        ],
        "tasks_head": ["任务", "`--prefix`", "规模"],
        "tasks": [
            ["日线 + 复权", "`stock/1d/`、`stock/adj_factor/`、`reference/trade_calendar.parquet`",
             "{daily_pack_files} 个文件，{daily_pack_size}"],
            ["某一年的 1 分钟线", "`stock/1m/2024/`（换成目标年份）", "每年约 {m1_year_min}–{m1_year_max}"],
            ["全部 1 分钟线", "`stock/1m/`", "{m1_files} 个文件，{m1_gb} GB"],
            ["全部基本面数据", "`fundamental/`", "{fund_files} 个文件，{fund_size}"],
            ["历史财报与估值", "`fundamental/financials_pit/`、`fundamental/valuation_daily/`", "{finval_files} 个文件，{finval_size}"],
            ["业绩预告与快报", "`fundamental/earnings_forecast/`、`fundamental/earnings_express/`", "{est_files} 个文件，{est_size}"],
            ["分红送转", "`fundamental/dividends/`", "{div_files} 个文件，{div_size}"],
            ["参考表", "`reference/`", "{ref_files} 个文件，{ref_size}"],
            ["宽基指数", "`index/1d/`、`index/1m/`", "{idx_files} 个文件，{idx_size}"],
            ["全部数据", "不加 `--prefix`", "{files} 个文件，{gb} GB"],
        ],
        "load_h": "5. 读取：pandas 与 pyarrow",
        "load_p": "1 分钟线与日线共用 8 列（`ts, symbol, open, high, low, close, volume, amount`）；`volume` 单位是股，`amount` 单位是元。",
        "load": _LOAD_CODE["zh"],
        "load2": _LOAD2_CODE,
        "rules_h": "6. 口径速查",
        "rules": [
            "`ts`：1 分钟为 K 线**结束**时刻（`09:30` 集合竞价，`09:31` 覆盖 09:30:00–09:30:59，每天 241 根）；日线为当日 00:00 UTC 的毫秒值。",
            "单位：`volume` 为股，`amount` 为元，已统一换算。",
            "复权：读取全部年份的 `stock/adj_factor/*.parquet`，把 `.SH/.SZ/.BJ` 映射为 `.XSHG/.XSHE/.XBSE`（`.NQ` 行不参与），按 `(symbol, date)` 做 backward asof；后复权 = 原始价 × 因子，前复权 = 原始价 × f(t) / f(锚定日)，只作用于价格；无因子的股票按 1.0。",
            "指数：`index/1d`、`index/1m` 的文件名与代码用 `.SH` / `.SZ` / `.CSI`。",
            "停牌：2026-09 及以前的全天停牌以 241 根零成交平盘 K 线表示；2026-10 起记录在 `reference/suspensions.parquet`。",
            "文件状态：`sealed` 已归档、内容固定；`open` 当期仍在追加。",
        ],
        "l2_h": "7. Level-2 十档与逐笔（可选）",
        "l2_p": "需要十档盘口或逐笔明细时，另取 [Level-2 分享]({l2_share_full})（链接已含提取码 `{l2_code}`）：2026 年 9–11 月共 59 个交易日，CSV 含股票、ETF 与可转债，11 月另有股票 Parquet 版；价格为 ×10000 整数、数量为股。",
        "done_h": "8. 完成标准",
        "done": [
            "所选范围内的每个文件都通过 `size` 与 `sha256` 校验。",
            "向用户报告：本地路径、下载文件数、覆盖日期范围、失败文件列表（如有）。",
            "不要把 `manifest.json` 或 parquet 文件复制进代码仓库。",
        ],
        "kw": ["A股 数据 AI 助手 下载", "parquet 行情 自动同步", "A股 分钟线 校验 sha256",
               "AI agent A-share data", "量化数据 自动下载"],
    },
    "en": {
        "seo_title": "Instructions for AI agents: set up, choose, download, verify and load A-share Parquet data",
        "desc": "Steps an AI agent can execute to fetch this A-share Parquet dataset: clone the repository, install the official drive skill and log in, choose the scope before downloading, verify SHA256, and load with pandas / pyarrow.",
        "h1": "Instructions for AI agents",
        "answer": "An executable brief: set up and log in with the drive skill, choose the download scope for the task, download with the repository's sync script and verify every SHA256, then read with pandas or pyarrow. The data covers {start} to {end}: {files} files, {gb} GB, every file under 48 MB.",
        "lede": "Written for AI agents. Follow the steps in order; each can be verified before moving on.",
        "steps": [
            {
                "h": "0. Three conventions first",
                "p": [
                    "The 1-minute `ts` is the bar **END** time: `09:30` is the opening call-auction bar, 241 bars per day.",
                    "Bars and reference tables use `.XSHG` / `.XSHE` / `.XBSE`; adjustment factors use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ`), so map them before joining; index file names use `.SH` / `.SZ` / `.CSI`.",
                    "Choose the scope for the task first (step 2): the full dataset is {gb} GB and most tasks need only part of it.",
                ],
                "code": None,
            },
            {
                "h": "1. Set up",
                "p": [
                    "Clone this repository to get the sync script `sync_datahub.py`, and confirm Python 3.9+ and Node.js are available:",
                    "Install the official Quark Drive skill from https://github.com/quark-clouddrive/quarkclouddrive_offical and note the path of its command-line entry `quark-drive.cjs` (search the skill's install directory for that file name if unsure).",
                    "Call the skill's `login`, hand the generated link or QR code to the user to scan, then confirm with `get-user-info`. Ask the user for a local directory (referred to as `./a-stock-data`).",
                ],
                "code": _SETUP_CODE,
            },
            {
                "h": "2. Choose what to download",
                "p": [
                    "Pick path prefixes for the task from the table; each one becomes a `--prefix` argument of the sync script. For an exact list, read `files[].path` in `manifest.json` at the share root first.",
                ],
                "code": None,
                "table": True,
            },
            {
                "h": "3. Download",
                "p": [
                    "Run the sync script. Pass the share link with its passcode as `--share-url` (the script parses `?pwd=` itself). It downloads only new or changed files, writes to a temp file, replaces atomically after the SHA256 matches and retries on failure. Re-run the same command for daily updates.",
                ],
                "code": _SYNC_CODE,
            },
            {
                "h": "4. Verify every file",
                "p": [
                    "Check size and SHA256 against `manifest.json` again after downloading. Files with `state` `sealed` are archived and fixed; `open` files are still being appended in the current period. On a mismatch, wait 1–2 minutes, re-fetch `manifest.json` and the file, then retry.",
                ],
                "code": _VERIFY_CODE,
            },
        ],
        "tasks_head": ["Task", "`--prefix`", "Size"],
        "tasks": [
            ["Daily bars + adjustment", "`stock/1d/`, `stock/adj_factor/`, `reference/trade_calendar.parquet`",
             "{daily_pack_files} files, {daily_pack_size}"],
            ["One year of 1-minute bars", "`stock/1m/2024/` (use the target year)", "about {m1_year_min}–{m1_year_max} per year"],
            ["All 1-minute bars", "`stock/1m/`", "{m1_files} files, {m1_gb} GB"],
            ["All fundamentals", "`fundamental/`", "{fund_files} files, {fund_size}"],
            ["Statements + daily valuation", "`fundamental/financials_pit/`, `fundamental/valuation_daily/`", "{finval_files} files, {finval_size}"],
            ["Earnings guidance + flash reports", "`fundamental/earnings_forecast/`, `fundamental/earnings_express/`", "{est_files} files, {est_size}"],
            ["Dividends", "`fundamental/dividends/`", "{div_files} files, {div_size}"],
            ["Reference tables", "`reference/`", "{ref_files} files, {ref_size}"],
            ["Broad indices", "`index/1d/`, `index/1m/`", "{idx_files} files, {idx_size}"],
            ["Everything", "no `--prefix`", "{files} files, {gb} GB"],
        ],
        "load_h": "5. Load it: pandas and pyarrow",
        "load_p": "1-minute and daily bars share 8 columns (`ts, symbol, open, high, low, close, volume, amount`); `volume` is in shares and `amount` in CNY.",
        "load": _LOAD_CODE["en"],
        "load2": _LOAD2_CODE,
        "rules_h": "6. Conventions at a glance",
        "rules": [
            "`ts`: 1-minute bars use the bar **END** time (`09:30` call auction, `09:31` covers 09:30:00–09:30:59, 241 bars per day); daily bars store 00:00 UTC of the day in milliseconds.",
            "Units: `volume` in shares, `amount` in CNY, already converted.",
            "Adjustment: read every `stock/adj_factor/*.parquet`, map `.SH/.SZ/.BJ` to `.XSHG/.XSHE/.XBSE` (leave out `.NQ` rows), backward-asof join on `(symbol, date)`; backward-adjusted = raw x factor, forward-adjusted = raw x f(t) / f(anchor date), prices only; stocks with no factor use 1.0.",
            "Indices: `index/1d` and `index/1m` file names and codes use `.SH` / `.SZ` / `.CSI`.",
            "Suspensions: up to 2026-09, a full-day suspension is 241 zero-volume flat bars; from 2026-10 they are listed in `reference/suspensions.parquet`.",
            "File status: `sealed` is archived and fixed; `open` is still being appended.",
        ],
        "l2_h": "7. Level-2 depth and ticks (optional)",
        "l2_p": "If the task needs book depth or tick detail, fetch the [Level-2 share]({l2_share_full}) (the link carries passcode `{l2_code}`): 59 trading days from September to November 2026; the CSV set covers stocks, ETFs and convertible bonds and November also has a stocks Parquet set. Prices are x10000 integers and volume is in shares.",
        "done_h": "8. Definition of done",
        "done": [
            "Every file in the chosen scope passes the `size` and `sha256` check.",
            "Report back: local path, file count, date range covered, and any failed files.",
            "Never copy `manifest.json` or parquet files into a code repository.",
        ],
        "kw": ["A-share data for AI agents", "parquet market data sync", "A-share minute data sha256",
               "AI agent dataset download", "quant data automation"],
    },
}
