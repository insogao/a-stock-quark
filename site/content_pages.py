"""Bilingual page copy for the static site (no numbers that the manifest owns)."""

from __future__ import annotations

UI = {
    "zh": {
        "nav_home": "首页",
        "nav_datasets": "数据集",
        "nav_quality": "数据质量",
        "nav_faq": "常见问题",
        "nav_l2": "L2 试用",
        "nav_agents": "给 AI 助手",
        "lang_switch": "English",
        "skip": "跳到正文",
        "footer_note": "免费公开的 A 股行情与参考数据。所有页面为静态 HTML，无外部脚本、无跟踪器。",
        "footer_links": "仓库",
        "built": "页面生成于",
        "data_through": "数据更新至",
        "md_source": "本页 Markdown 原文",
        "md_machine": "机器可读文件",
        "manifest": "数据版本",
        "download_title": "下载数据",
        "download_body": "夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。",
        "download_code": "提取码",
        "download_link": "打开分享链接",
        "l2_download_title": "下载 Level-2 试用包",
        "l2_download_body": "与正式 v2 分开发布。试用包覆盖 2026-09 至 2026-11，含十档快照、逐笔委托与逐笔成交；先选格式再下载。",
        "l2_download_link": "打开试用分享链接",
        "l2_passcode": "提取码",
        "l2_formats": "格式与覆盖",
        "l2_contents": "数据内容",
        "l2_units": "单位与时间口径",
        "l2_months": "月度覆盖",
        "l2_check": "独立交叉核对",
        "l2_caveats": "试用版注意事项",
        "l2_trial_badge": "试用发布 · 独立于 v2 正式树",
        "l2_table_kind": "类型",
        "l2_table_desc": "内容",
        "l2_table_format": "格式",
        "l2_table_months": "月份",
        "l2_table_universe": "品种",
        "l2_table_layout": "结构",
        "l2_table_month": "月份",
        "l2_table_days": "交易日",
        "l2_table_status": "状态",
        "l2_none_missing": "无缺失",
        "l2_total": "合计",
        "l2_check_head": ["比较项", "样本", "结果"],
        "quickstart_title": "3 行 Python 读第一根 bar",
        "quickstart_note": "先 `pip install \"polars[pyarrow]\"`，把分享目录挂在当前路径，然后：",
        "trust_title": "为什么可以信任这份数据",
        "datasets_title": "数据集",
        "datasets_body": "20 个数据集：5 个行情 / 指数数据集和 15 张参考表。逐个给出字段、单位、分年覆盖与已知口径。",
        "datasets_answer": "本索引包含 {n} 个数据集：5 个行情 / 指数数据集与 15 张参考表，全树 {files} 个文件、{gb} GB；1 分钟线与日线覆盖 {start} 至 {end}。下载在夸克网盘 v2 分享（提取码 b9dp），每个交易日更新。",
        "datasets_link": "查看全部数据集",
        "facts_title": "一眼看懂",
        "seo_note": "本页与各数据集页列出可核对的字段、行数与日期范围；数字随 `manifest.json` 每日重新生成。",
        "filters": "筛选数据集（名称、路径、关键字）",
        "filter_count": "显示 {n} / {total} 个数据集",
        "table_dataset": "数据集",
        "table_path": "路径",
        "table_range": "时间范围",
        "table_rows": "行数",
        "table_files": "文件数",
        "table_update": "更新",
        "table_detail": "详情",
        "files": "文件",
        "rows": "行数",
        "size": "容量",
        "range": "时间范围",
        "state": "文件状态",
        "schema_title": "字段与单位",
        "coverage_title": "分年覆盖",
        "coverage_index": "指数覆盖",
        "coverage_file": "文件与覆盖",
        "caveats_title": "已知口径与注意事项",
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
        "state_sealed": "sealed",
        "state_open": "open",
        "download_this": "下载这份数据",
        "index_name": "数据集",
        "breadcrumb": "数据集",
        "related": "相关页面",
        "related_quality": "数据质量与校验",
        "related_faq": "常见问题",
        "no_range": "—（映射表）",
        "index_points": "指数点位",
        "back_index": "返回数据集总览",
        "home": "首页",
        "quality_title": "数据质量与校验",
        "faq_title": "常见问题",
    },
    "en": {
        "nav_home": "Home",
        "nav_datasets": "Datasets",
        "nav_quality": "Data quality",
        "nav_faq": "FAQ",
        "nav_l2": "L2 trial",
        "nav_agents": "For AI agents",
        "lang_switch": "中文",
        "skip": "Skip to content",
        "footer_note": "Free, public A-share market and reference data. Every page is static HTML with no external scripts and no trackers.",
        "footer_links": "Repository",
        "built": "Page generated",
        "data_through": "Data through",
        "md_source": "Markdown source of this page",
        "md_machine": "Machine-readable files",
        "manifest": "Data version",
        "download_title": "Download the data",
        "download_body": "Public share, no account needed. Read `manifest.json` at the share root first, then verify `size` and `sha256` for each file.",
        "download_code": "Passcode",
        "download_link": "Open the share link",
        "l2_download_title": "Download the Level-2 trial package",
        "l2_download_body": "Released separately from the v2 tree. The trial covers 2026-09 to 2026-11 with 10-level snapshots, order-by-order submissions and trades; pick a format first.",
        "l2_download_link": "Open the trial share link",
        "l2_passcode": "Passcode",
        "l2_formats": "Formats and coverage",
        "l2_contents": "What is inside",
        "l2_units": "Units and time convention",
        "l2_months": "Coverage by month",
        "l2_check": "Independent cross-check",
        "l2_caveats": "Trial caveats",
        "l2_trial_badge": "Trial release · separate from the v2 tree",
        "l2_table_kind": "Record type",
        "l2_table_desc": "Contents",
        "l2_table_format": "Format",
        "l2_table_months": "Months",
        "l2_table_universe": "Universe",
        "l2_table_layout": "Layout",
        "l2_table_month": "Month",
        "l2_table_days": "Trading days",
        "l2_table_status": "Status",
        "l2_none_missing": "none missing",
        "l2_total": "Total",
        "l2_check_head": ["Comparison", "Sample", "Result"],
        "quickstart_title": "Read your first bar in 3 lines of Python",
        "quickstart_note": "Run `pip install \"polars[pyarrow]\"`, place the share root on the current path, then:",
        "trust_title": "Why this data can be trusted",
        "datasets_title": "Datasets",
        "datasets_body": "20 datasets: 5 quote/index sets and 15 reference tables, each with schema, units, yearly coverage and known caveats.",
        "datasets_answer": "This index lists {n} datasets: 5 quote/index sets and 15 reference tables, {files} files and {gb} GB in total, with 1-minute and daily bars from {start} to {end}. Download from the v2 public share on Quark Drive (passcode b9dp); updated every trading day.",
        "datasets_link": "Browse all datasets",
        "facts_title": "At a glance",
        "seo_note": "This page and every dataset page list checkable columns, row counts and date ranges. The numbers are regenerated from `manifest.json` on each build.",
        "filters": "Filter datasets (name, path, keyword)",
        "filter_count": "Showing {n} / {total} datasets",
        "table_dataset": "Dataset",
        "table_path": "Path",
        "table_range": "Date range",
        "table_rows": "Rows",
        "table_files": "Files",
        "table_update": "Update",
        "table_detail": "Detail",
        "files": "Files",
        "rows": "Rows",
        "size": "Size",
        "range": "Date range",
        "state": "File state",
        "schema_title": "Columns and units",
        "coverage_title": "Coverage by year",
        "coverage_index": "Index coverage",
        "coverage_file": "File and coverage",
        "caveats_title": "Known caveats",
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
        "state_sealed": "sealed",
        "state_open": "open",
        "download_this": "Download this dataset",
        "index_name": "Dataset",
        "breadcrumb": "Datasets",
        "related": "Related pages",
        "related_quality": "Data quality and verification",
        "related_faq": "FAQ",
        "no_range": "— (mapping table)",
        "index_points": "Index points",
        "back_index": "Back to all datasets",
        "home": "Home",
        "quality_title": "Data quality and verification",
        "faq_title": "Frequently asked questions",
    },
}

HOME = {
    "zh": {
        "h1": "A 股全市场 1 分钟 K 线历史数据（2011–2026）",
        "seo_title": "A股 1分钟K线 历史数据 下载 2011-2026 parquet | 全市场含退市 | a-stock-quark",
        "desc": "免费 A 股全市场行情库：{files} 个 Parquet 文件、{gb} GB、{rows} 行，1 分钟线与日线覆盖 {start} 至 {end}，含 15 张参考表，每个交易日更新。",
        "lede": "一个完全免费的 A 股行情库：{files} 个 Parquet 文件、{gb} GB、{rows} 行，1 分钟线与日线覆盖 {start} 至 {end}，包含 5,957 只证券（含退市）与 15 张参考表；文件全部公开下载，无需注册，每个交易日收盘后增量更新。",
        "answer": "a-stock-quark 是免费公开的 A 股全市场行情库：{files} 个 Parquet 文件、{gb} GB、{rows} 行，1 分钟线与日线覆盖 {start} 至 {end}，含 5,957 只证券（含退市）、15 张参考表与 Level-2 试用包。下载入口是夸克网盘 v2 分享（提取码 b9dp），每个交易日收盘后更新，无需注册。",
        "stats": [
            ("数据文件", "{files}", "个 Parquet 文件，最大 46.1 MB"),
            ("总容量", "{gb} GB", "全树小于 48 MB / 文件"),
            ("总行数", "{rows}", "1 分钟线 + 日线 + 参考表"),
            ("时间跨度", "{start} → {end}", "1 分钟线与日线"),
            ("证券数量", "5,957", "含已退市"),
            ("更新频率", "每交易日", "收盘后约 17:00"),
        ],
        "trust": [
            "**逐文件 SHA256。** `manifest.json` 是唯一真值，登记每个文件的大小、行数、日期范围、状态与哈希；`sealed` 文件永不修改，下载后可逐字节校验。",
            "**独立逐笔级交叉核对。** 110 只股票上与独立逐笔聚合结果对比：1 分钟收盘价一致率 99.97%，成交量在 100 股以内 99.85%；日线开高低收 100% 一致。",
            "**内部一致性。** 1 分钟首根开盘价与日线一致率 98.0%；1 分钟汇总成交量与日线中位相对差 0.002%，99.86% 的股票日在 2% 以内。",
            "**事件式复权因子。** 因子是累计比值，历史值不随新除权变化；带 `available_date` 的参考表按当时可见版本取数，避免未来信息。",
            "**密封留出期。** 2026-10-01 及以后的数据只用于留出评估，不参与训练、调参或特征选择，边界由使用者自己守。",
            "**可增量同步。** 全部 {files} 个文件都小于 48 MB（最大 46.1 MB），按清单只拉变更文件即可完成每日同步。",
        ],
        "quickstart": """import polars as pl

lf = pl.scan_parquet("stock/1m/**/*.parquet")
print(lf.filter(pl.col("symbol") == "600000.XSHG").head(10).collect())""",
        "chips_title": "数据构成",
        "chips": [
            ("1 分钟线", "3,509,183,692 行", "2011-01-04 起，按月分片"),
            ("日线", "14,371,980 行", "一年一个文件"),
            ("参考表", "15 张 / 77 个文件", "主表、日历、涨跌停、股本、行业、解禁等"),
            ("指数日线", "9 个宽基指数", "39,356 行"),
        ],
        "notes_title": "使用前请知道",
        "notes": [
            "1 分钟 `ts` 是 bar 结束时刻：`09:30` 是集合竞价 bar，`09:31` 覆盖 09:30:00–09:30:59，全天 241 根。",
            "复权因子是变更事件表，不是日频表；按 `(symbol, date)` 向后 asof 对齐。",
            "v2 树自 2026-12-15 起是唯一更新版本；旧 v1 链接仍可下载，但数据冻结在 2026-12-10，不要合并两棵树。",
            "另有 2026-09 至 2026-11 的 Level-2 试用包（十档快照、逐笔委托与逐笔成交），独立发布，不并入 v2。",
        ],
        "cta_quality": "查看校验方法与交叉核对结果",
        "cta_faq": "阅读常见问题",
        "cta_l2": "查看 Level-2 试用包",
    },
    "en": {
        "h1": "China A-share 1-minute K-line history (2011–2026)",
        "seo_title": "Free China A-share market data: 1-minute K-lines and daily bars (2011–2026)",
        "desc": "Free China A-share market dataset: {files} Parquet files, {gb} GB, {rows} rows, 1-minute and daily bars from {start} to {end}, 15 reference tables, updated every trading day.",
        "lede": "A completely free China A-share dataset: {files} Parquet files, {gb} GB and {rows} rows, with 1-minute and daily bars from {start} to {end}, 5,957 securities including delisted names, and 15 reference tables. Every file is publicly downloadable without an account, and the tree is updated after each trading close.",
        "answer": "a-stock-quark is a free, public China A-share market dataset: {files} Parquet files, {gb} GB and {rows} rows, with 1-minute and daily bars from {start} to {end}, 5,957 securities including delisted names, 15 reference tables and a Level-2 trial package. Download it from the v2 public share on Quark Drive (passcode b9dp); it is updated after each trading close with no account required.",
        "stats": [
            ("Data files", "{files}", "Parquet files, largest 46.1 MB"),
            ("Total size", "{gb} GB", "every file under 48 MB"),
            ("Total rows", "{rows}", "1-minute + daily + reference"),
            ("Date span", "{start} → {end}", "1-minute and daily bars"),
            ("Securities", "5,957", "including delisted names"),
            ("Update", "Every trading day", "around 17:00 CST"),
        ],
        "trust": [
            "**Per-file SHA256.** `manifest.json` is the single source of truth for size, rows, date range, state and hash. `sealed` files never change, and every download can be verified byte for byte.",
            "**Independent tick-level cross-check.** Against independently aggregated ticks for 110 stocks: 99.97% of 1-minute closes match and 99.85% of volumes agree within 100 shares; daily open/high/low/close match 100%.",
            "**Internal consistency.** The first 1-minute open matches the daily bar for 98.0% of cases; aggregated 1-minute volume differs from daily volume by a 0.002% median relative gap, with 99.86% of stock-days within 2%.",
            "**Event-based adjustment factors.** Factors are cumulative ratios, so past adjusted values do not change when a new ex-date arrives; tables with `available_date` are read as of the version visible at the time.",
            "**Sealed holdout.** Data from 2026-10-01 onward is for holdout evaluation only and is excluded from training, tuning and feature selection; the user keeps that boundary.",
            "**Incremental sync.** All {files} files are under 48 MB (largest 46.1 MB), so a daily sync only needs the changed files listed in the manifest.",
        ],
        "quickstart": """import polars as pl

lf = pl.scan_parquet("stock/1m/**/*.parquet")
print(lf.filter(pl.col("symbol") == "600000.XSHG").head(10).collect())""",
        "chips_title": "What is inside",
        "chips": [
            ("1-minute bars", "3,509,183,692 rows", "from 2011-01-04, split by month"),
            ("Daily bars", "14,371,980 rows", "one file per year"),
            ("Reference tables", "15 tables / 77 files", "master, calendar, limits, capital, industry, unlocks"),
            ("Index bars", "9 broad indices", "39,356 rows"),
        ],
        "notes_title": "Read this before you start",
        "notes": [
            "The 1-minute `ts` is the bar END time: `09:30` is the call-auction bar, `09:31` covers 09:30:00–09:30:59, and there are 241 bars per day.",
            "Adjustment factors are a change-event table, not a daily table; align them with a backward asof join on `(symbol, date)`.",
            "The v2 tree is the only updated version from 2026-12-15. The old v1 link still works but is frozen at 2026-12-10; never merge the two trees.",
            "A Level-2 trial package for 2026-09 to 2026-11 (10-level snapshots, order submissions and trades) is released separately and is not part of v2.",
        ],
        "cta_quality": "See the verification method and cross-check results",
        "cta_faq": "Read the FAQ",
        "cta_l2": "View the Level-2 trial package",
    },
}

QUALITY = {
    "zh": {
        "seo_title": "A股 数据 质量 校验 SHA256 交叉核对 parquet | a-stock-quark",
        "desc": "这份 A 股行情库如何校验：逐文件 SHA256、manifest 真值、独立逐笔级交叉核对、内部一致性、时间戳口径与密封留出期。",
        "h1": "数据质量与校验",
        "lede": "发布树不靠形容词证明自己：每个文件都有 SHA256，口径写进字段和文档，关键数字用独立逐笔聚合与内部一致性两组结果交叉核对。下面是可以复算的部分。",
        "answer": "本页给出可复算的校验结果：全树 1,275 个文件逐一登记 SHA256、行数与日期范围；2026-11-10 的独立逐笔核对中，110 只股票的 1 分钟收盘价一致率 99.97%、成交量 99.85% 落在 100 股以内，日线开高低收 100% 一致。数据下载在夸克网盘 v2 分享（提取码 b9dp）。",
        "sections": {
            "hash": "1. 逐文件校验",
            "hash_body": "`manifest.json` 登记每个文件的 `size`、`rows`、`min_date` / `max_date`、`state` 与 `sha256`，是下载与同步的唯一真值。建议顺序：先比 `size`，再算 `sha256`；`sealed` 文件永不修改，`open` 文件表示当期仍在追加。若校验失败，等 1–2 分钟后重新拉取 `manifest.json` 与该文件再试，避免把上传过程中的瞬时状态当成损坏。",
            "qa": "2. 独立逐笔级交叉核对",
            "qa_body": "2026-11-10 抽取 120 个代码，其中 116 个可用（6 个为可转债，不纳入股票比对）。用独立的逐笔成交与快照聚合出 1 分钟线和日线，再与本库逐值比较。样本只用于一致率，不用于任何市场统计。",
            "internal": "3. 内部一致性",
            "internal_body": "同一交易日的 1 分钟线与日线互相核对：首根开盘价应等于日线开盘价；分钟成交量汇总应接近日线成交量。差异主要来自零股与盘后固定价格交易，属于已知口径而不是随机噪声。",
            "ts": "4. 时间戳口径",
            "ts_body": "1 分钟 `ts` 是 bar 的**结束**时刻，不是开始时刻。`09:30` 是开盘集合竞价 bar；`09:31` bar 覆盖 09:30:00–09:30:59；之后每根 bar 依此类推，直到 `15:00`，全天 241 根。独立核对同时验证了这一约定：时刻 t 的快照归属 `floor(t / 1m) + 1` 的 bar。日线 `ts` 是当日 00:00（UTC）的毫秒值。",
            "holdout": "5. 密封留出期",
            "holdout_body": "`2026-10-01` 及以后的数据只用于留出评估，不参与训练、调参、特征选择或任何形式的样本内拟合。数据照常发布，边界由使用者自己守：建模加载时按 `ts < 2026-10-01` 切片，评估时才放开。筹码分布、解禁、增减持等参考表同理，按 `date` / `unlock_date` / `ann_date` 落在 2026-10-01 及以后的行处理。",
            "limits": "6. 已知边界",
            "limits_body": "分钟线来自撮合成交快照聚合，不含逐笔明细；停牌、涨跌停、ST、名称变更请用对应参考表，不要从价格推断；指数日线为点位口径，深市指数的成交量与成交额为成分股口径。2026-12-14 新增的三张参考表（筹码分布、限售解禁、股东增减持）没有迁移前版本，`verified_against_legacy` 为 `false`，其余文件均与迁移前数据逐日核对。",
            "changelog": "7. 变更记录",
        },
        "qa_table_head": ["比较项", "样本", "结果"],
        "qa_rows": [
            ["1 分钟收盘价 vs 独立逐笔聚合", "110 只股票", "99.97% 完全相等"],
            ["1 分钟成交量 vs 独立逐笔聚合", "110 只股票", "99.85% 在 100 股以内"],
            ["日线开高低收 vs 独立逐笔聚合", "110 只股票", "100% 完全相等"],
            ["日线成交额 vs 独立逐笔聚合", "110 只股票", "100% 相等（相对误差约 1e-8）"],
            ["日线成交量 vs 独立逐笔聚合", "110 只股票", "92.7% 完全相等，其余为零股尾差 24–49 股"],
            ["1 分钟首根开盘 vs 日线开盘", "全市场", "98.0% 一致"],
            ["1 分钟汇总成交量 vs 日线成交量", "全市场", "中位相对差 0.002%，99.86% 在 2% 以内"],
        ],
        "internal_rows": [
            ["首根开盘价", "98.0% 与日线开盘一致"],
            ["成交量汇总", "中位相对差 0.002%；99.86% 的股票日在 2% 以内"],
            ["差异来源", "零股与盘后固定价格交易，已知且可解释"],
        ],
        "changelog_items": [
            ("2026-12-09", "首个公开版本，统一 `history/` + `daily/` 布局，分钟线滚动分片均小于 48 MB。"),
            ("2026-12-12", "发布树切换到 v2 目录结构，按年月分片，逐文件大小核对 0 缺失、0 不符。"),
            ("2026-12-14", "新增筹码分布、限售解禁、股东增减持三张参考表，全树 1,275 个文件 / 41.17 GB。"),
            ("2026-12-15", "v2 成为唯一更新树；v1 冻结在 2026-12-10，仅保留历史下载。"),
        ],
        "state_note": "当前数据版本",
    },
    "en": {
        "seo_title": "China A-share data quality, SHA256 verification and cross-checks | a-stock-quark",
        "desc": "How this A-share dataset is verified: per-file SHA256, a manifest source of truth, independent tick-level cross-checks, internal consistency, timestamp convention and a sealed holdout.",
        "h1": "Data quality and verification",
        "lede": "The published tree does not rely on adjectives. Every file has a SHA256, conventions live in the schema and docs, and the key numbers are cross-checked against independent tick aggregation and internal consistency. Here is what you can recompute.",
        "answer": "This page reports recomputable checks: all 1,275 files are registered with a SHA256, row count and date range, and in the independent tick cross-check of 2026-11-10, 110 stocks show a 99.97% exact match on 1-minute closes, 99.85% of volumes within 100 shares, and a 100% match on daily open/high/low/close. The data is downloadable from the v2 public share on Quark Drive (passcode b9dp).",
        "sections": {
            "hash": "1. Per-file verification",
            "hash_body": "`manifest.json` records `size`, `rows`, `min_date` / `max_date`, `state` and `sha256` for every file, and is the single source of truth for downloads and sync. Compare `size` first, then `sha256`; `sealed` files never change while `open` files are still being appended. If a check fails, wait a minute or two and re-fetch both the manifest and the file instead of treating a transient upload state as corruption.",
            "qa": "2. Independent tick-level cross-check",
            "qa_body": "On 2026-11-10, 120 codes were sampled and 116 were usable (6 were convertible bonds and excluded from the stock comparison). Independent tick trades and snapshots were aggregated into 1-minute and daily bars, then compared value by value with this dataset. The sample is used only for match rates, never for market statistics.",
            "internal": "3. Internal consistency",
            "internal_body": "For the same trading day, 1-minute and daily bars are checked against each other: the first minute open should equal the daily open, and summed minute volume should be close to daily volume. Differences come mainly from odd lots and after-hours fixed-price trades, which are a known convention rather than random noise.",
            "ts": "4. Timestamp convention",
            "ts_body": "The 1-minute `ts` is the bar's **end** time, not its start. `09:30` is the opening call-auction bar; the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. The independent check confirms this rule: a snapshot at time t belongs to bar `floor(t / 1m) + 1`. The daily `ts` is 00:00 UTC of that date in milliseconds.",
            "holdout": "5. Sealed holdout",
            "holdout_body": "Data from `2026-10-01` onward is used only for holdout evaluation and is excluded from training, tuning, feature selection and any in-sample fitting. It is published as usual, but the user keeps the boundary: slice with `ts < 2026-10-01` when loading for modelling and open it only for evaluation. The same applies to reference tables by `date` / `unlock_date` / `ann_date` falling on or after 2026-10-01.",
            "limits": "6. Known boundaries",
            "limits_body": "Minute bars are aggregated from matching snapshots, not tick trades. Use the reference tables for suspensions, price limits, ST status and name changes instead of inferring them from prices. Index bars are index levels, and Shenzhen index volume/amount cover constituents. The three reference tables added on 2026-12-14 (chip distribution, unlock schedule, shareholder trades) have no pre-migration version and carry `verified_against_legacy = false`; every other file was checked day by day against the pre-migration data.",
            "changelog": "7. Change log",
        },
        "qa_table_head": ["Comparison", "Sample", "Result"],
        "qa_rows": [
            ["1-minute close vs independent tick aggregation", "110 stocks", "99.97% exactly equal"],
            ["1-minute volume vs independent tick aggregation", "110 stocks", "99.85% within 100 shares"],
            ["Daily OHLC vs independent tick aggregation", "110 stocks", "100% exactly equal"],
            ["Daily amount vs independent tick aggregation", "110 stocks", "100% equal (relative error about 1e-8)"],
            ["Daily volume vs independent tick aggregation", "110 stocks", "92.7% exactly equal; the rest differ by an odd-lot remainder of 24–49 shares"],
            ["First 1-minute open vs daily open", "Full market", "98.0% match"],
            ["Summed 1-minute volume vs daily volume", "Full market", "0.002% median relative gap; 99.86% within 2%"],
        ],
        "internal_rows": [
            ["First minute open", "98.0% match with the daily open"],
            ["Volume aggregation", "0.002% median relative gap; 99.86% of stock-days within 2%"],
            ["Source of differences", "Odd lots and after-hours fixed-price trades, known and explainable"],
        ],
        "changelog_items": [
            ("2026-12-09", "First public release with a unified `history/` + `daily/` layout; every rolling minute part stayed under 48 MB."),
            ("2026-12-12", "The publish tree moved to the v2 layout with monthly parts; per-file size check found 0 missing and 0 mismatched files."),
            ("2026-12-14", "Added chip distribution, unlock schedule and shareholder-trade tables; the whole tree held 1,275 files / 41.17 GB."),
            ("2026-12-15", "v2 became the only updated tree; v1 is frozen at 2026-12-10 and kept for historical downloads."),
        ],
        "state_note": "Current data version",
    },
}

FAQ = {
    "zh": {
        "seo_title": "A股 历史数据 常见问题 下载 复权 校验 停牌 | a-stock-quark",
        "desc": "关于这份免费 A 股数据集的常见问题：是否免费、更新频率、校验方法、复权口径、时间戳、停牌、退市股票与 v1/v2 区别。",
        "h1": "常见问题",
        "lede": "关于下载、字段口径和使用方式的短答案；细节在数据集页与数据质量页。",
        "answer": "速答：这份 A 股数据免费、公开、每个交易日更新；1 分钟线与日线覆盖 2011-01-04 至 2026-12-10，全树 1,275 个文件 / 41.17 GB；下载在夸克网盘 v2 分享（提取码 b9dp）；1 分钟 `ts` 是 bar 结束时刻。",
        "items": [
            ("哪里可以免费下载 A 股 1 分钟历史数据？", "夸克网盘 v2 公开分享 https://pan.quark.cn/s/751796d2385a，提取码 `b9dp`，不需要注册。1 分钟线按月分片放在 `stock/1m/<YYYY>/`，覆盖 2011-01-04 至 2026-12-10，共 3,509,183,692 行。"),
            ("有 A 股分钟线的 Parquet 数据吗？", "有。`stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` 是 Parquet 格式，1 分钟线与日线共用同一套 8 列 schema（`ts, symbol, open, high, low, close, volume, amount`），Polars、PyArrow、DuckDB 都能直接扫描目录。"),
            ("这份 A 股数据完全免费吗？", "是。数据通过公开网盘分享，不需要注册、付费或提供邮箱。网站是纯静态页面，没有分析脚本、外部字体或跟踪器。"),
            ("可以用于商业用途吗？", "数据以免费研究用途提供，仓库暂未附正式许可证（`LICENSE` 为 TBD）。商用、再分发或对外提供服务前，请自行确认授权与合规范围。"),
            ("A 股数据多久更新一次？", "每个交易日收盘后（约 17:00）增量更新。非交易日不新增数据；具体版本号与日期写在根目录 `manifest.json` 与仓库状态文件中。"),
            ("下载后怎么校验文件是否完整？", "先读根目录 `manifest.json`，按 `files[].size` 比较字节数，再计算 `sha256` 对比。`sealed` 文件理论上永不变化；`open` 文件当日仍可能追加。校验失败时等 1–2 分钟重试，而不是直接覆盖。"),
            ("1 分钟 bar 的 `ts` 是开始还是结束时间？", "结束时间。`09:30` 是开盘集合竞价 bar，`09:31` bar 覆盖 09:30:00–09:30:59，依此类推到 `15:00`，全天 241 根。这一约定已用独立逐笔聚合核对。"),
            ("复权价怎么算？", "复权因子是变更事件表，不是日频表。先按 `(symbol, date)` 向后 asof 对齐并前向填充，再算：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。复权只作用于价格，成交量与成交额不乘因子。"),
            ("包含退市股票吗？", "包含。证券主表有 5,957 只证券，含已退市；用 `list_date` / `delist_date` 确定存续区间，不要用行情首末行反推。"),
            ("为什么有些停牌日没有 K 线？", "2011 至 2026-09，全天停牌股票会填充 241 根零成交平盘 bar；2026-10 起不再伪造，停牌写在 `reference/suspensions.parquet`，缺口分类写在 `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`。"),
            ("股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE` 是什么？", "分别表示上交所、深交所、北交所。有两处例外：`stock/adj_factor/` 沿用旧口径 `.SH` / `.SZ` / `.BJ` / `.NQ`（如 `600000.SH`），对齐前先映射（`.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，`.NQ` 无 v2 对应直接丢弃）；指数日线/分钟线文件名用 `.SH` / `.SZ` / `.CSI`。"),
            ("v1 和 v2 两份数据有什么区别？", "v2 自 2026-12-15 起是唯一更新树：分钟线按月分片、日线按年一份、复权因子按年一份。v1 链接仍可下载，但数据冻结在 2026-12-10；两棵树的同一交易日应逐值相等，发现不一致请报数据问题，不要合并。"),
            ("2026-10-01 之后的留出期数据还能用吗？", "能下载，但只用于留出评估，不参与训练、调参或特征选择。建模加载时按 `ts < 2026-10-01` 切片，评估时才放开。"),
            ("A 股 Level-2 逐笔数据在哪里下载？", "独立试用包 https://pan.quark.cn/s/fb9b51845360，提取码 `dZqV`。覆盖 2026-09 至 2026-11 共 59 个交易日，含十档快照、逐笔委托与逐笔成交；CSV 含 ETF 与可转债，2026-11 另有仅股票的 Parquet 重构集。价格为 ×10000 整数、数量为股。"),
            ("有没有给 AI 助手的下载说明？", "有。`ai-agents.html` 是一份可执行步骤：安装官方网盘 Skill、扫码登录、保存分享、按清单下载并用 SHA256 校验，另附常见任务该取哪些文件与 pandas / pyarrow 读取代码。"),
        ],
    },
    "en": {
        "seo_title": "China A-share dataset FAQ: download, adjustment, verification | a-stock-quark",
        "desc": "Answers about this free A-share dataset: cost, update cadence, verification, adjusted prices, timestamps, suspensions, delisted stocks and the v1/v2 difference.",
        "h1": "Frequently asked questions",
        "lede": "Short answers on downloading, conventions and usage; the dataset pages and the data-quality page carry the detail.",
        "answer": "Quick answers: the A-share data is free, public and updated every trading day; 1-minute and daily bars cover 2011-01-04 to 2026-12-10, 1,275 files and 41.17 GB in total; download it from the v2 public share on Quark Drive (passcode b9dp); the 1-minute `ts` is the bar END time.",
        "items": [
            ("Where can I download free A-share 1-minute historical data?", "From the v2 public share on Quark Drive: https://pan.quark.cn/s/751796d2385a, passcode `b9dp`, no account needed. Minute bars are split by month under `stock/1m/<YYYY>/` and cover 2011-01-04 to 2026-12-10, 3,509,183,692 rows in total."),
            ("Is there free China A-share minute data in Parquet format?", "Yes. `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` is Parquet, and 1-minute and daily bars share one 8-column schema (`ts, symbol, open, high, low, close, volume, amount`), so Polars, PyArrow and DuckDB can scan the directory directly."),
            ("Is the data completely free?", "Yes. It is shared through a public drive link with no account, payment or email required. The site is static HTML with no analytics, external fonts or trackers."),
            ("Can I use it commercially?", "The data is provided for free research use, and the repository does not yet carry a formal licence (`LICENSE` is TBD). Confirm the permitted scope before commercial use, redistribution or building a paid service on it."),
            ("How often is the A-share data updated?", "After each trading close, around 17:00 CST. No rows are added on non-trading days; the version and date are recorded in `manifest.json` at the share root and in the repository status file."),
            ("How do I verify a download?", "Read `manifest.json` at the share root, compare `files[].size`, then compute `sha256`. `sealed` files should never change; `open` files may still be appended that day. If a check fails, retry after a minute or two instead of overwriting immediately."),
            ("Is the 1-minute `ts` the start or the end of the bar?", "The end. `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and so on through `15:00`, for 241 bars per day. An independent tick aggregation confirmed the rule."),
            ("How are adjusted prices computed?", "Adjustment factors are a change-event table, not a daily one. Align by backward asof on `(symbol, date)` and carry forward, then compute: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Adjustment applies to prices only, not volume or amount."),
            ("Does it include delisted stocks?", "Yes. The securities master lists 5,957 securities including delisted names. Use `list_date` / `delist_date` to define each lifespan rather than inferring from the first and last bar."),
            ("Why are some suspended days missing bars?", "From 2011 to 2026-09, fully suspended stocks are filled with 241 zero-volume flat bars. From 2026-10 that fill stops; suspensions are in `reference/suspensions.parquet` and gap categories in `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`."),
            ("What do the symbol suffixes `.XSHG` / `.XSHE` / `.XBSE` mean?", "Shanghai, Shenzhen and Beijing exchanges respectively. There are two exceptions: `stock/adj_factor/` keeps the legacy `.SH` / `.SZ` / `.BJ` / `.NQ` suffixes (e.g. `600000.SH`) - map `.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE` and drop `.NQ` (no v2 counterpart) before aligning; and index daily/minute file names use `.SH` / `.SZ` / `.CSI`."),
            ("What is the difference between v1 and v2?", "v2 has been the only updated tree since 2026-12-15: minute bars split by month, daily bars and adjustment factors by year. The v1 link still downloads but is frozen at 2026-12-10. The same trading day should match value for value across both trees; report any mismatch instead of merging them."),
            ("Can I still use data from 2026-10-01 onward?", "You can download it, but it is sealed holdout: use it only for evaluation, not for training, tuning or feature selection. Slice with `ts < 2026-10-01` when loading for modelling and open it only for evaluation."),
            ("Where can I download A-share Level-2 tick data?", "From the separate trial share: https://pan.quark.cn/s/fb9b51845360, passcode `dZqV`. It covers 2026-09 to 2026-11 (59 trading days) with 10-level snapshots, order submissions and trades; the CSV package includes ETFs and convertible bonds, and a stocks-only Parquet rebuild is available for 2026-11. Prices are x10000 integers and volume is in shares."),
            ("Are there instructions for AI agents?", "Yes. `ai-agents.html` is a step-by-step, copy-pasteable guide: install the official drive skill, log in by QR code, save the share, download from the manifest and verify SHA256, plus which files to fetch for common tasks and pandas / pyarrow loading code."),
        ],
    },
}

L2 = {
    "zh": {
        "h1": "Level-2 十档快照与逐笔明细（3 个月试用）",
        "seo_title": "A股 Level-2 十档快照 逐笔委托 逐笔成交 试用数据 下载 CSV parquet",
        "desc": "免费 Level-2 试用数据：2026-09 至 2026-11 共 59 个交易日、无缺失，含十档快照、逐笔委托与逐笔成交；CSV 含 ETF 与可转债，另有仅股票的 parquet 重构集；价格 ×10000，数量为股。",
        "lede": "这是正式发布树之外的试用附件：覆盖 2026-09（21 个交易日）、2026-10（17 个）和 2026-11（21 个），合计 59 个交易日，没有缺失日。它补上 v2 分钟线没有的盘口深度与逐笔明细，并用 2026-11-10 的独立核对给出可复算的一致率。",
        "answer": "Level-2 试用包覆盖 2026-09 至 2026-11 共 59 个交易日，含十档快照、逐笔委托与逐笔成交；CSV 版含 ETF 与可转债，2026-11 另有仅股票的 Parquet 重构集。免费下载在夸克网盘（https://pan.quark.cn/s/fb9b51845360，提取码 dZqV），与 v2 正式树分开发布。",
        "badge": "试用发布 · 独立于 v2 正式树",
        "facts": [
            ("覆盖月份", "2026-09 至 2026-11"),
            ("交易日", "59"),
            ("数据内容", "十档快照 · 逐笔委托 · 逐笔成交"),
            ("格式", "CSV / Parquet"),
            ("价格单位", "×10000"),
            ("数量单位", "股"),
        ],
        "formats_intro": "两种格式的覆盖范围不同，先确认要哪一种：",
        "formats": [
            ["CSV 原始包", "2026-09 至 2026-11", "股票、ETF、可转债",
             "每个代码每个交易日三个文件：十档快照、逐笔委托、逐笔成交"],
            ["Parquet 重构集", "仅 2026-11", "仅股票",
             "列名与类型统一，适合直接扫描；不含 ETF 与可转债"],
        ],
        "contents_intro": "每个交易日、每个代码都包含以下三类记录：",
        "contents": [
            ["十档快照", "最新价、成交量与成交额；申买 / 申卖各 10 档的价格、数量与委托笔数；累计委买 / 委卖量等"],
            ["逐笔委托", "每笔委托的序号、时间、类型、价格与数量；深市与沪市的委托类型编码不同"],
            ["逐笔成交", "每笔成交的序号、时间、价格、数量与主动方向（买 / 卖）"],
        ],
        "units_intro": "",
        "units": [
            "价格为整数，实际价格 = 字段值 ÷ 10000（元）；不要直接与 v2 的元单位混算。",
            "数量单位为股，不需要再乘 100。",
            "十档 = 申买 1–10 档与申卖 1–10 档，各档带价格、数量与委托笔数。",
            "需要分钟线时自行聚合：时刻 t 的快照归属 floor(t / 1m) + 1 的 bar，与 v2 的 241 根 bar 口径一致。",
            "逐笔表保留交易所原始时间与序号，不预聚合、不重采样。",
        ],
        "months": [
            ["2026-09", "21", "无缺失"],
            ["2026-10", "17", "无缺失"],
            ["2026-11", "21", "无缺失"],
        ],
        "months_total": ["合计", "59", "无缺失"],
        "check_intro": "2026-11-10 抽样 120 个代码，116 个在包内（其中 6 只为可转债）；股票比对用 110 只。用独立的快照与逐笔重新聚合后，与本库逐值比较：",
        "check_rows": [
            ["快照时间戳 vs 独立快照", "116 个代码", "中位 99.7% 相同"],
            ["同一时刻的价格", "116 个代码", "100% 相等"],
            ["累计成交额", "116 个代码", "100% 相等（误差 ≤ 1 元）"],
            ["快照聚合 1m 收盘 vs v2 1m", "110 只股票", "99.97% 完全相等"],
            ["快照聚合 1m 成交量 vs v2 1m", "110 只股票", "99.85% 在 100 股以内"],
            ["逐笔成交聚合 1d 开高低收 vs v2 1d", "110 只股票", "100% 完全相等"],
            ["逐笔成交聚合 1d 成交额 vs v2 1d", "110 只股票", "100% 相等（相对误差约 1e-8）"],
            ["逐笔成交聚合 1d 成交量 vs v2 1d", "110 只股票", "92.7% 完全相等，其余为零股尾差 24–49 股"],
            ["逐笔成交聚合 1m 收盘 vs v2 1m", "110 只股票", "79%（v2 1m 由快照聚合，分钟边界归属不同）"],
            ["逐笔成交聚合 1m 成交量 vs v2 1m", "110 只股票", "34%（同上，属方法差异）"],
        ],
        "check_note": "单只最低为 601319.SH 的 83.8%。1 分钟一致率低于日线是预期结果：v2 的 1 分钟线由快照聚合，逐笔成交在分钟边界会落到相邻 bar；日线开高低收仍 100% 一致。",
        "caveats": [
            "试用版只提供这 3 个月，不承诺后续更新；长期、每日增量的数据仍以 v2 发布树为准。",
            "2026-10-01 及以后属于密封留出期：数据照常提供，但不要用于训练、调参或特征选择；2026-09 不受此限制。",
            "CSV 含 ETF 与可转债（123xxx / 127xxx）；v2 的 stock/1m 不含可转债，按代码前缀过滤。",
            "只有 2026-11 提供仅股票的 parquet；需要 2026-09 与 2026-10 时请用 CSV。",
            "试用包不写入 manifest.json，也不参与每日增量同步；完整性以分享目录内的文件为准。",
            "价格为 ×10000 整数、数量为股；与 v2 的元 / 股口径不同，混用前先换算。",
            "这是试用发布，字段与文件命名可能在下一次试用中调整；长期接口以 v2 为准。",
        ],
        "closing": "试用包与正式数据分开发布：如果研究只需要 1 分钟线和日线，直接用 v2；需要盘口深度或逐笔明细，再从试用包开始。",
        "kw": ["A股 Level-2 数据", "十档 盘口 数据 下载", "逐笔成交 逐笔委托 parquet",
               "A股 高频 数据 试用", "Level-2 快照 CSV"],
    },
    "en": {
        "h1": "Level-2 10-level snapshots and tick-by-tick detail (3-month trial)",
        "seo_title": "China A-share Level-2 trial data: 10-level snapshots, orders and trades",
        "desc": "Free Level-2 trial data for 2026-09 to 2026-11: 59 trading days with none missing, 10-level snapshots, order submissions and trades; CSV with ETFs and convertible bonds plus a stocks-only Parquet set; prices x10000, volume in shares.",
        "lede": "This is a trial attachment outside the main publish tree: 2026-09 (21 trading days), 2026-10 (17) and 2026-11 (21), 59 trading days in total with none missing. It adds the order-book depth and tick detail that the v2 minute bars do not carry, and reports recomputable match rates from the independent check on 2026-11-10.",
        "answer": "The Level-2 trial covers 2026-09 to 2026-11, 59 trading days, with 10-level snapshots, order submissions and trades; the CSV package includes ETFs and convertible bonds, and a stocks-only Parquet rebuild is available for 2026-11. Free download from Quark Drive (https://pan.quark.cn/s/fb9b51845360, passcode dZqV), released separately from the v2 tree.",
        "badge": "Trial release · separate from the v2 tree",
        "facts": [
            ("Months covered", "2026-09 to 2026-11"),
            ("Trading days", "59"),
            ("Contents", "10-level snapshots · orders · trades"),
            ("Formats", "CSV / Parquet"),
            ("Price unit", "x10000"),
            ("Volume unit", "shares"),
        ],
        "formats_intro": "The two formats cover different ground; pick one first:",
        "formats": [
            ["CSV raw package", "2026-09 to 2026-11", "Stocks, ETFs, convertible bonds",
             "Three files per code per trading day: 10-level snapshots, orders, trades"],
            ["Parquet rebuild", "2026-11 only", "Stocks only",
             "Unified column names and types for direct scans; no ETFs or convertible bonds"],
        ],
        "contents_intro": "Every code, every trading day, carries three record types:",
        "contents": [
            ["10-level snapshot", "Last price, volume and turnover; bid/ask levels 1–10 with price, size and order counts; cumulative bid/ask size and more"],
            ["Order submission", "Sequence, time, type, price and size for every order; type codes differ between Shenzhen and Shanghai"],
            ["Trade", "Sequence, time, price, size and aggressor side (buy/sell) for every trade"],
        ],
        "units_intro": "",
        "units": [
            "Prices are integers: actual price = field / 10000 CNY. Do not mix them with v2's CNY fields without converting.",
            "Volume is already in shares; do not multiply by 100.",
            "10 levels means bid 1–10 and ask 1–10, each with price, size and order count.",
            "To build minute bars, aggregate yourself: a snapshot at time t belongs to bar floor(t / 1m) + 1, matching the 241-bar convention in v2.",
            "Tick tables keep exchange time and sequence as-is; they are not pre-aggregated or resampled.",
        ],
        "months": [
            ["2026-09", "21", "none missing"],
            ["2026-10", "17", "none missing"],
            ["2026-11", "21", "none missing"],
        ],
        "months_total": ["Total", "59", "none missing"],
        "check_intro": "On 2026-11-10, 120 codes were sampled and 116 were in the package (6 of them convertible bonds); the stock comparison used 110. Independent snapshot and tick aggregation was compared value by value with this dataset:",
        "check_rows": [
            ["Snapshot timestamps vs independent snapshots", "116 codes", "99.7% identical at the median"],
            ["Price at the same timestamp", "116 codes", "100% equal"],
            ["Cumulative turnover", "116 codes", "100% equal (within CNY 1)"],
            ["Snapshot-aggregated 1m close vs v2 1m", "110 stocks", "99.97% exactly equal"],
            ["Snapshot-aggregated 1m volume vs v2 1m", "110 stocks", "99.85% within 100 shares"],
            ["Trade-aggregated 1d OHLC vs v2 1d", "110 stocks", "100% exactly equal"],
            ["Trade-aggregated 1d turnover vs v2 1d", "110 stocks", "100% equal (relative error about 1e-8)"],
            ["Trade-aggregated 1d volume vs v2 1d", "110 stocks", "92.7% exactly equal; the rest differ by an odd-lot remainder of 24–49 shares"],
            ["Trade-aggregated 1m close vs v2 1m", "110 stocks", "79% (v2 1m is snapshot-aggregated, so minute boundaries differ)"],
            ["Trade-aggregated 1m volume vs v2 1m", "110 stocks", "34% (same method difference)"],
        ],
        "check_note": "The lowest single code is 601319.SH at 83.8%. Lower 1-minute agreement than daily is expected: v2 minute bars are aggregated from snapshots, so trades near a minute boundary land in a neighbouring bar; daily OHLC still matches 100%.",
        "caveats": [
            "The trial covers only these three months and promises no further updates; the v2 tree remains the source for long-history, daily-incremental data.",
            "Data from 2026-10-01 onward is sealed holdout: it is provided as usual, but must not be used for training, tuning or feature selection. 2026-09 is not affected.",
            "The CSV package includes ETFs and convertible bonds (123xxx / 127xxx); v2 `stock/1m` does not include convertible bonds, so filter by code prefix.",
            "Only 2026-11 has the stocks-only Parquet set; use CSV for 2026-09 and 2026-10.",
            "The trial package is not listed in `manifest.json` and takes no part in daily incremental sync; verify against the files in the share directory.",
            "Prices are x10000 integers and volume is in shares, unlike v2's CNY/shares units; convert before mixing.",
            "This is a trial release, so fields and file naming may change in the next trial; treat v2 as the long-term interface.",
        ],
        "closing": "The trial and the main dataset are released separately: if your research only needs 1-minute and daily bars, use v2; if you need book depth or tick detail, start with the trial.",
        "kw": ["China A-share Level-2 data", "10-level order book download",
               "tick trades and orders parquet", "A-share high-frequency trial data", "Level-2 snapshot CSV"],
    },
}

# Copy for the "instructions for AI agents" page. Every directive is imperative so
# an agent can execute it without reading the rest of the site.
AI_AGENTS = {
    "zh": {
        "seo_title": "给 AI 助手的下载说明：A 股 Parquet 行情安装 下载 校验 读取",
        "desc": "AI 助手可直接执行的 A 股 Parquet 数据获取步骤：安装官方网盘 Skill、扫码登录、保存分享、按清单下载、SHA256 校验、按任务选文件，以及 pandas / pyarrow 读取代码与密封留出期规则。",
        "h1": "给 AI 助手的下载说明",
        "answer": "本页是一份可执行说明：用官方网盘 Skill 登录后保存公开分享，按 `manifest.json` 只拉需要的文件，逐个校验 SHA256，再用 pandas 或 pyarrow 读取；数据覆盖 2011-01-04 至 2026-12-10，1,275 个文件 / 41.17 GB，全部小于 48 MB。",
        "lede": "面向 AI 助手，不面向浏览器用户。按顺序执行，每一步都能独立验证；遇到阻塞先确认上一步成功，再继续。",
        "steps": [
            {
                "h": "0. 先记住三条硬规则",
                "p": [
                    "数据是 Parquet，按 `<本地目录>/stock/…` 组织；所有文件都小于 48 MB，首次全量也可以自动拉取。",
                    "只使用 v2 分享（旧 v1 已冻结在 2026-12-10，不要与 v2 合并）。",
                    "1 分钟 `ts` 是 bar 的**结束**时刻；`09:30` 是集合竞价 bar，全天 241 根。不要把 `ts` 当成开始时间。",
                ],
                "code": None,
            },
            {
                "h": "1. 安装官方网盘 Skill 并登录",
                "p": [
                    "从 `https://github.com/quark-clouddrive/quarkclouddrive_offical` 安装官方 Skill。",
                    "调用该 Skill 的 `login`，把生成的授权链接或二维码交给用户；用户扫码确认后完成授权。",
                    "用 `get-user-info` 验证登录成功，然后请用户指定一个本地保存根目录（示例记为 `./a-stock-data`）。",
                ],
                "code": None,
            },
            {
                "h": "2. 保存分享并首次下载",
                "p": [
                    "把分享 `https://pan.quark.cn/s/751796d2385a`（提取码 `b9dp`）保存到用户自己的网盘，再按相对路径下载到 `<本地目录>`。",
                    "优先使用仓库自带的同步脚本，它只拉变更文件、原子替换、校验 SHA256 并在失败时重试：",
                ],
                "code": """python sync_datahub.py \\
  --cli "<path/to/quark-drive.cjs>" \\
  --share-url "https://pan.quark.cn/s/751796d2385a" \\
  --passcode "b9dp" \\
  --local-dir "./a-stock-data\"""",
            },
            {
                "h": "3. 按任务选择文件，不要盲拉全树",
                "p": [
                    "全树 1,275 个文件、41.17 GB；多数任务只需要其中一个子集。先读 `manifest.json` 的 `files[].path`，再决定下载范围。",
                ],
                "code": None,
            },
            {
                "h": "4. 校验每个文件",
                "p": [
                    "下载后立刻校验。`sealed` 文件永不修改；`open` 文件表示当期仍在追加，同一天内可能变化。校验失败时等待 1–2 分钟，重新拉取 `manifest.json` 与该文件后重试。",
                ],
                "code": """import hashlib, json, pathlib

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
        bad.append((e["path"], "missing"))
    elif p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])""",
            },
        ],
        "tasks_head": ["任务", "需要的文件", "说明"],
        "tasks": [
            ["只要日线", "`stock/1d/<YYYY>.parquet`（16 个）+ `stock/adj_factor/<YYYY>.parquet` + `reference/trade_calendar.parquet`",
             "日线与复权因子都是一年一份；先拉日历再按交易日对齐。"],
            ["某一年的 1 分钟线", "`stock/1m/<YYYY>/*.parquet`", "该年 34–125 个按月分片，数量取决于成交密度。"],
            ["全量 1 分钟线", "`stock/1m/**`（1,157 个文件，40.50 GB）", "按月分片，可逐月增量下载。"],
            ["最近增量", "`manifest.json` 中 `state == \"open\"` 的文件（当月分钟线分片、当年日线、当年复权因子、当年涨跌停/股本/筹码表）", "每类 `open` 文件都还会追加或重写，`sealed` 文件不再变化。"],
            ["参考表", "`reference/**`（77 个文件）", "主表、日历、停牌、涨跌停、股本、行业、筹码、解禁、增减持。"],
            ["指数日线", "`index/1d/*.parquet`（9 个文件）", "指数文件名用 `.SH` / `.SZ` / `.CSI`。"],
        ],
        "load_h": "5. 读取：pandas 与 pyarrow",
        "load_p": "1 分钟线与日线共用 8 列（`ts, symbol, open, high, low, close, volume, amount`）；`volume` 单位是股，`amount` 单位是元。",
        "load": """import pandas as pd

# 一年日线
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# 一个月分钟线
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# 参考表
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")""",
        "load2": """import pyarrow.dataset as ds

d = ds.dataset("a-stock-data/stock/1m/2024", format="parquet")
t = d.to_table(filter=ds.field("symbol") == "600000.XSHG")
df = t.to_pandas()""",
        "rules_h": "6. 口径与硬规则",
        "rules": [
            "`ts`：1 分钟为 bar **结束**时刻（`09:30` 集合竞价，`09:31` 覆盖 09:30:00–09:30:59，241 根/日）；日线为当日 00:00 UTC 的毫秒值。",
            "单位：`volume` 为股（已由手 ×100），`amount` 为元（已由千元 ×1000），不需要再换算。",
            "复权：因子是变更事件表，按 `(symbol, date)` 向后 asof 对齐；后复权 = 原始价 × 因子，前复权 = 原始价 × f(t) / f(锚定日)，只作用于价格。",
            "密封留出期：`2026-10-01` 及以后只用于评估，不得进入训练、调参或特征选择；加载时按 `ts < 2026-10-01` 切片。",
            "`sealed` 文件永不修改；只有 `open` 文件会追加。发现 `sha256` 不一致时重试，不要覆盖或混用来源。",
            "股票代码用 `.XSHG` / `.XSHE` / `.XBSE`；两处例外：`stock/adj_factor/` 用 `.SH` / `.SZ` / `.BJ` / `.NQ`（映射 `.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，丢弃 `.NQ`），`index/1d`、`index/1m` 用 `.SH` / `.SZ` / `.CSI`。",
            "停牌：2011–2026-09 的全天停牌填 241 根零成交平盘 bar；2026-10 起不伪造，查 `reference/suspensions.parquet`。",
        ],
        "l2_h": "7. Level-2 试用包（可选）",
        "l2_p": "需要十档盘口或逐笔明细时，另取试用包 `https://pan.quark.cn/s/fb9b51845360`（提取码 `dZqV`）：2026-09 至 2026-11 共 59 个交易日，CSV 含 ETF 与可转债，2026-11 另有仅股票的 Parquet 集合；价格为 ×10000、数量为股，与 v2 的元 / 股口径不同。",
        "done_h": "8. 完成标准",
        "done": [
            "`manifest.json` 中所有已下载文件通过 `size` 与 `sha256` 校验，或明确记录缺失项。",
            "向用户报告：本地路径、下载文件数、覆盖日期范围、失败文件列表。",
            "不要把 `manifest.json` 或 parquet 文件复制进代码仓库。",
        ],
        "kw": ["A股 数据 AI 助手 下载", "parquet 行情 自动同步", "A股 分钟线 校验 sha256",
               "AI agent A-share data", "量化数据 自动下载"],
    },
    "en": {
        "seo_title": "Instructions for AI agents: download and verify A-share Parquet data",
        "desc": "Copy-pasteable steps for an AI agent to fetch this A-share Parquet dataset: install the official drive skill, log in by QR code, save the share, download from the manifest, verify SHA256, pick files by task, and load with pandas / pyarrow.",
        "h1": "Instructions for AI agents",
        "answer": "This page is an executable brief: log in with the official drive skill, save the public share, download only the files listed in `manifest.json`, verify each SHA256, then read with pandas or pyarrow. The dataset covers 2011-01-04 to 2026-12-10: 1,275 files, 41.17 GB, every file under 48 MB.",
        "lede": "Written for an AI agent, not for a browser visitor. Follow the steps in order; each one can be verified independently before moving on.",
        "steps": [
            {
                "h": "0. Three hard rules first",
                "p": [
                    "The data is Parquet under `<local dir>/stock/…`; every file is under 48 MB, so a full first pull can be automated.",
                    "Use the v2 share only. The old v1 tree is frozen at 2026-12-10; never merge the two.",
                    "The 1-minute `ts` is the bar **END** time: `09:30` is the call-auction bar and there are 241 bars per day. Never treat it as the start.",
                ],
                "code": None,
            },
            {
                "h": "1. Install the official drive skill and log in",
                "p": [
                    "Install the official skill from `https://github.com/quark-clouddrive/quarkclouddrive_offical`.",
                    "Call its `login` command and hand the generated link or QR code to the user; the user scans or approves it.",
                    "Verify with `get-user-info`, then ask the user for a local root directory (referred to as `./a-stock-data`).",
                ],
                "code": None,
            },
            {
                "h": "2. Save the share and pull the first copy",
                "p": [
                    "Save `https://pan.quark.cn/s/751796d2385a` (passcode `b9dp`) to the user's drive, then download it into `<local dir>` keeping relative paths.",
                    "Prefer the repository's sync script: it pulls changed files only, replaces atomically, verifies SHA256 and retries on failure.",
                ],
                "code": """python sync_datahub.py \\
  --cli "<path/to/quark-drive.cjs>" \\
  --share-url "https://pan.quark.cn/s/751796d2385a" \\
  --passcode "b9dp" \\
  --local-dir "./a-stock-data\"""",
            },
            {
                "h": "3. Pick files for the task instead of pulling everything",
                "p": [
                    "The full tree is 1,275 files and 41.17 GB; most tasks need a small subset. Read `files[].path` in `manifest.json` first, then decide what to download.",
                ],
                "code": None,
            },
            {
                "h": "4. Verify every file",
                "p": [
                    "Verify immediately after download. `sealed` files never change; `open` files are still being appended and may change within the day. On a mismatch, wait 1–2 minutes, re-fetch `manifest.json` and the file, then retry.",
                ],
                "code": """import hashlib, json, pathlib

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
        bad.append((e["path"], "missing"))
    elif p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])""",
            },
        ],
        "tasks_head": ["Task", "Files needed", "Notes"],
        "tasks": [
            ["Daily bars only", "`stock/1d/<YYYY>.parquet` (16 files) + `stock/adj_factor/<YYYY>.parquet` + `reference/trade_calendar.parquet`",
             "Daily bars and factors are one file per year; align on the calendar first."],
            ["One year of 1-minute bars", "`stock/1m/<YYYY>/*.parquet`", "34–125 monthly parts for that year, depending on trading density."],
            ["All 1-minute bars", "`stock/1m/**` (1,157 files, 40.50 GB)", "Split by month, so it can be pulled incrementally."],
            ["Latest increment", "the files with `state == \"open\"` in `manifest.json` (current-month minute parts, current-year daily, factor, price-limit, share-capital and chip tables)", "Every `open` file may still be appended or rewritten; `sealed` files do not change."],
            ["Reference tables", "`reference/**` (77 files)", "Master, calendar, suspensions, limits, capital, industry, chips, unlocks, trades."],
            ["Index bars", "`index/1d/*.parquet` (9 files)", "Index file names use `.SH` / `.SZ` / `.CSI`."],
        ],
        "load_h": "5. Load it: pandas and pyarrow",
        "load_p": "1-minute and daily bars share 8 columns (`ts, symbol, open, high, low, close, volume, amount`); `volume` is in shares and `amount` is in CNY.",
        "load": """import pandas as pd

# One year of daily bars
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# One month of minute bars
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# A reference table
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")""",
        "load2": """import pyarrow.dataset as ds

d = ds.dataset("a-stock-data/stock/1m/2024", format="parquet")
t = d.to_table(filter=ds.field("symbol") == "600000.XSHG")
df = t.to_pandas()""",
        "rules_h": "6. Conventions and hard rules",
        "rules": [
            "`ts`: 1-minute bars use the bar **END** time (`09:30` call auction, `09:31` covers 09:30:00–09:30:59, 241 bars per day); daily bars store 00:00 UTC of the day in milliseconds.",
            "Units: `volume` is in shares (already multiplied from lots by 100) and `amount` is in CNY (already multiplied from thousands), so no conversion is needed.",
            "Adjustment: factors are a change-event table; align with a backward asof on `(symbol, date)`. Backward-adjusted = raw x factor; forward-adjusted = raw x f(t) / f(anchor date); prices only.",
            "Sealed holdout: data from `2026-10-01` onward is evaluation-only and must not enter training, tuning or feature selection; slice with `ts < 2026-10-01` when loading.",
            "`sealed` files never change; only `open` files are appended. On a `sha256` mismatch, retry rather than overwrite or mixing sources.",
            "Stock symbols use `.XSHG` / `.XSHE` / `.XBSE`; two exceptions: `stock/adj_factor/` uses `.SH` / `.SZ` / `.BJ` / `.NQ` (map `.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE`, drop `.NQ`), and `index/1d` / `index/1m` use `.SH` / `.SZ` / `.CSI`.",
            "Suspensions: fully suspended stocks are filled with 241 zero-volume flat bars from 2011 to 2026-09; from 2026-10 the fill stops, so read `reference/suspensions.parquet`.",
        ],
        "l2_h": "7. Level-2 trial package (optional)",
        "l2_p": "If the task needs book depth or tick detail, fetch the trial package `https://pan.quark.cn/s/fb9b51845360` (passcode `dZqV`): 2026-09 to 2026-11, 59 trading days. The CSV package includes ETFs and convertible bonds, and a stocks-only Parquet set covers 2026-11. Prices are x10000 and volume is in shares, unlike v2's CNY/share units.",
        "done_h": "8. Definition of done",
        "done": [
            "Every downloaded file passes the `size` and `sha256` check against `manifest.json`, or is explicitly reported as missing.",
            "Report back to the user: local path, file count, date range covered, and any failed files.",
            "Never copy `manifest.json` or parquet files into a code repository.",
        ],
        "kw": ["A-share data for AI agents", "parquet market data sync", "A-share minute data sha256",
               "AI agent dataset download", "quant data automation"],
    },
}
