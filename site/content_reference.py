"""Reference-table page metadata."""

from __future__ import annotations

from model import S

REFERENCE_DATASETS = [
    {
        "id": "trade-calendar",
        "kind": "ref",
        "exact": "reference/trade_calendar.parquet",
        "path": "reference/trade_calendar.parquet",
        "coverage": "file",
        "range_hint": ("1990-12-19", "2027-12-31"),
        "zh": {
            "name": "交易日历（1990–2027）",
            "seo_title": "A股 交易日历 数据 下载 parquet 1990-2027 开市日",
            "desc": "A 股交易日历，1990-12-19 至 2027-12-31，9,040 个开市日；列为 date、is_open、prev_open、next_open，适合回测对齐与调仓日计算。",
            "intro": "`reference/trade_calendar.parquet` 是一张 4 列的交易日历，覆盖 1990-12-19 至 2027-12-31，共 9,040 个开市日。每行给出该日期是否为开市日，以及前一个和后一个开市日，便于回测中对齐调仓日、计算持有期和补齐缺失日期。",
            "kw": ["A股 交易日历 下载", "交易日历 parquet", "回测 调仓日 日历",
                   "1990-2027 开市日", "A股 休市安排"],
        },
        "en": {
            "name": "Trading calendar (1990–2027)",
            "seo_title": "China A-share trading calendar download 1990-2027 parquet",
            "desc": "China A-share trading calendar, 1990-12-19 to 2027-12-31, 9,040 open days; columns date, is_open, prev_open and next_open for backtest alignment.",
            "intro": "`reference/trade_calendar.parquet` is a four-column trading calendar covering 1990-12-19 to 2027-12-31 with 9,040 open days. Each row says whether the date is open and gives the previous and next open day, which simplifies rebalance alignment, holding-period maths and date completion in backtests.",
            "kw": ["China A-share trading calendar", "trading days parquet",
                   "backtest rebalance calendar", "1990-2027 market open days"],
        },
        "update": {
            "zh": "随发布更新；2027-12-31 之前的部分属于交易所计划，后续可能修订。",
            "en": "Updated with releases. Dates up to 2027-12-31 are the exchange plan and may be revised later.",
        },
        "caveats": {
            "zh": [
                "未来日期是交易所计划，不是既成事实；回测时仍应加 `date <= t` 保护。",
                "表只有 4 列，不含半天交易、临时休市等特殊安排。",
                "`prev_open` / `next_open` 在边界处可能为 null。",
            ],
            "en": [
                "Future dates are the published exchange plan, not history; keep a `date <= t` guard in backtests.",
                "The table has four columns only and does not encode half-days or ad-hoc closures.",
                "`prev_open` / `next_open` may be null at the boundaries.",
            ],
        },
        "schema": [
            S("date", "date32", "日期", "日历日期", "date", "Calendar date"),
            S("is_open", "bool", "—", "是否开市日", "—", "Whether the market is open"),
            S("prev_open", "date32", "日期", "前一个开市日", "date", "Previous open day"),
            S("next_open", "date32", "日期", "后一个开市日", "date", "Next open day"),
        ],
        "example": """import polars as pl

cal = pl.read_parquet("reference/trade_calendar.parquet")
open_days = cal.filter(pl.col("is_open"))
print(open_days.tail(5))""",
    },
    {
        "id": "securities-master",
        "kind": "ref",
        "exact": "reference/securities_master.parquet",
        "path": "reference/securities_master.parquet",
        "coverage": "file",
        "range_hint": ("1990-12-10", "2026-12-08"),
        "range_note": {
            "zh": "`list_date` 口径；含退市证券，`delist_date` 至 2026-12-11",
            "en": "`list_date` basis; includes delisted names, `delist_date` up to 2026-12-11",
        },
        "zh": {
            "name": "证券主表（含退市）",
            "seo_title": "A股 证券主表 股票列表 含退市 上市日 退市日 下载 parquet",
            "desc": "A 股证券主表，5,957 只（含退市），20 年上市与退市记录；列出交易所、板块、上市日、退市日、首末 bar 日与北交所口径列。",
            "intro": "`reference/securities_master.parquet` 是 5,957 只 A 股证券的主表，包含已退市股票。除代码、交易所和板块外，它还给出上市日、退市日、首末 bar 日期、最新简称，以及北交所专用的 `pre_bse_cutoff_date` 与 `neeq_select_date`。做全市场面板时，用这张表确定股票池与存续区间，不要从行情首末行反推上市日。",
            "kw": ["A股 股票列表 含退市", "证券主表 上市日 退市日 parquet",
                   "A股 全市场 股票池", "北交所 证券主表"],
        },
        "en": {
            "name": "Securities master (including delisted)",
            "seo_title": "China A-share securities master list, listing and delisting dates parquet",
            "desc": "Master table of 5,957 China A-share securities including delisted names, with exchange, board, listing and delisting dates, first/last bar dates and BSE-specific columns.",
            "intro": "`reference/securities_master.parquet` is the master table of 5,957 A-share securities, delisted names included. Beyond code, exchange and board, it provides listing and delisting dates, first and last bar dates, the latest short name, and BSE-specific `pre_bse_cutoff_date` and `neeq_select_date` columns. Use it to define the universe and each security's lifespan rather than inferring listing dates from the first bar.",
            "kw": ["China A-share stock list including delisted", "securities master parquet",
                   "listing and delisting dates", "A-share universe"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "上市日优先采用交易所记录，具体依据写在 `list_date_basis`；`list_date_is_first_bar` 标记上市日是否等于首根 bar 日。",
                "北交所股票在 `pre_bse_cutoff_date` 之前的行属于原精选层 / 新三板阶段，回测应按该列排除或单独处理。",
                "北交所的挂牌日与精选层起点不同，`bse_list_date` / `bse_list_basis` 单列说明，`neeq_select_date` 是原精选层日期。",
                "退市字段可能为空（仍在上市）；`delist_reason_class` / `delist_reason_title` 为退市原因分类。",
                "简称是当前最新值，历史简称请用 `reference/name_history.parquet`。",
            ],
            "en": [
                "Listing dates prefer the exchange record; the basis is in `list_date_basis`, and `list_date_is_first_bar` says whether it equals the first bar date.",
                "Rows before a BSE stock's `pre_bse_cutoff_date` belong to its former select-tier / NEEQ phase; exclude or handle them separately in backtests.",
                "BSE listing dates and select-tier dates differ; `bse_list_date` / `bse_list_basis` describe the former and `neeq_select_date` the latter.",
                "Delisting fields may be null for listed names; `delist_reason_class` / `delist_reason_title` classify the reason.",
                "The short name is the latest value; for historical names use `reference/name_history.parquet`.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("code", "string", "—", "6 位代码", "—", "6-digit code"),
            S("exchange", "string", "—", "`XSHG` / `XSHE` / `XBSE`", "—", "`XSHG` / `XSHE` / `XBSE`"),
            S("board", "string", "—", "板块，如 `main` / `star` / `chinext` / `bse`", "—", "Board, e.g. `main` / `star` / `chinext` / `bse`"),
            S("list_date", "date32", "日期", "上市日", "date", "Listing date"),
            S("delist_date", "date32", "日期", "退市日", "date", "Delisting date"),
            S("first_bar_date", "date32", "日期", "首根行情日期", "date", "First bar date"),
            S("last_bar_date", "date32", "日期", "末根行情日期", "date", "Last bar date"),
            S("name_latest", "string", "—", "最新证券简称", "—", "Latest short name"),
            S("list_date_is_first_bar", "bool", "—", "上市日是否等于首根 bar 日", "—", "Whether listing date equals first bar date"),
            S("list_date_basis", "string", "—", "上市日依据", "—", "Basis for the listing date"),
            S("delist_date_basis", "string", "—", "退市日依据", "—", "Basis for the delisting date"),
            S("bse_list_date", "date32", "日期", "北交所挂牌日", "date", "BSE listing date"),
            S("bse_list_basis", "string", "—", "北交所挂牌日依据", "—", "Basis for the BSE listing date"),
            S("pre_bse_cutoff_date", "date32", "日期", "北交所口径切分日", "date", "BSE cutoff date"),
            S("pre_bse_cutoff_quality", "string", "—", "切分日质量标记", "—", "Cutoff quality flag"),
            S("neeq_select_date", "date32", "日期", "原精选层日期", "date", "Former select-tier date"),
            S("delist_reason_class", "string", "—", "退市原因分类", "—", "Delisting reason class"),
            S("delist_reason_title", "string", "—", "退市原因标题", "—", "Delisting reason title"),
        ],
        "example": """import polars as pl

sec = pl.read_parquet("reference/securities_master.parquet")
live = sec.filter(pl.col("delist_date").is_null())
print(live.select(["symbol", "board", "list_date"]).head())""",
    },
    {
        "id": "name-history",
        "kind": "ref",
        "exact": "reference/name_history.parquet",
        "path": "reference/name_history.parquet",
        "coverage": "file",
        "range_hint": ("2010-01-04", "2026-09-30"),
        "range_note": {"zh": "`first_seen` .. `last_seen` 观测区间", "en": "`first_seen` .. `last_seen` observation window"},
        "zh": {
            "name": "证券简称变更",
            "seo_title": "A股 证券简称 变更历史 下载 parquet 股票改名记录",
            "desc": "A 股证券简称变更记录，2010-01-04 至 2026-09-30，9,611 行；每行给出简称与首次 / 末次观测日，并用边界不确定天数标注区间误差。",
            "intro": "`reference/name_history.parquet` 记录证券简称的历史区间：9,611 行，覆盖 2010-01-04 至 2026-09-30。每行是某只证券使用某个简称的观测区间，`first_seen` / `last_seen` 是实际观察到该简称的首末日期，`boundary_uncertainty_days` 说明边界可能提前或延后的天数。",
            "kw": ["A股 股票改名 历史", "证券简称 变更记录 parquet",
                   "股票 曾用名 数据", "ST 改名 历史"],
        },
        "en": {
            "name": "Security short-name history",
            "seo_title": "China A-share stock name change history download parquet",
            "desc": "Historical short names for A-share securities, 2010-01-04 to 2026-09-30, 9,611 rows, with first/last seen dates and a boundary-uncertainty field.",
            "intro": "`reference/name_history.parquet` records historical short names: 9,611 rows from 2010-01-04 to 2026-09-30. Each row is the observed window in which a security used a given short name; `first_seen` / `last_seen` are the dates the name was actually observed, and `boundary_uncertainty_days` states how many days the true boundary may differ.",
            "kw": ["China A-share name change history", "stock short name history parquet",
                   "former stock names", "ST name changes"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "区间是观测口径，不是公告口径；边界可能有误差，见 `boundary_uncertainty_days`。",
                "只覆盖 2010 年起，更早的简称不在表内。",
                "一只证券可以有多行；同一日期可能因观测重叠出现边界模糊，做逐日面板时需按日期选取。",
                "本表不是完整的公司行为历史，只记录简称变化。",
            ],
            "en": [
                "Windows are observation-based, not announcement-based; boundaries can be off by the days shown in `boundary_uncertainty_days`.",
                "Coverage starts in 2010; earlier names are not included.",
                "A security can have several rows, and overlapping observations can blur a boundary; pick by date when building a daily panel.",
                "This is not a full corporate-action history, only short-name changes.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("name", "string", "—", "证券简称", "—", "Security short name"),
            S("first_seen", "date32", "日期", "首次观测到该简称", "date", "First date observed"),
            S("last_seen", "date32", "日期", "末次观测到该简称", "date", "Last date observed"),
            S("boundary_uncertainty_days", "int32", "天", "区间边界可能误差", "days", "Possible boundary error"),
        ],
        "example": """import polars as pl

names = pl.read_parquet("reference/name_history.parquet")
one = names.filter(pl.col("symbol") == "000001.XSHE").sort("first_seen")
print(one)""",
    },
    {
        "id": "st-history",
        "kind": "ref",
        "exact": "reference/st_history.parquet",
        "path": "reference/st_history.parquet",
        "coverage": "file",
        "range_hint": ("1998-04-28", "2026-12-10"),
        "range_note": {"zh": "状态区间起止", "en": "Status interval start and end"},
        "zh": {
            "name": "ST 状态区间",
            "seo_title": "A股 ST 股票 历史 区间 数据 下载 parquet *ST 风险警示",
            "desc": "A 股 ST / *ST 状态区间表，1998-04-28 至 2026-12-10，2,843 段；含公告日、区间依据、区间天数与交易所名单核对天数。",
            "intro": "`reference/st_history.parquet` 给出 2,843 段 ST / *ST 状态区间，覆盖 1998-04-28 至 2026-12-10。每段包含 `st_type`、起止日期、公告日、名称变更原因和区间依据；`st_days_exchange_list` 是该区间在交易所名单中的天数，用于核对区间是否完整。",
            "kw": ["A股 ST股票 历史", "*ST 风险警示 区间 parquet",
                   "ST 摘帽 数据", "A股 特别处理 历史"],
        },
        "en": {
            "name": "ST status intervals",
            "seo_title": "China A-share ST and *ST status history download parquet",
            "desc": "ST / *ST status intervals for China A-shares, 1998-04-28 to 2026-12-10, 2,843 intervals with announcement date, basis, day counts and exchange-list reconciliation.",
            "intro": "`reference/st_history.parquet` holds 2,843 ST / *ST status intervals from 1998-04-28 to 2026-12-10. Each interval carries `st_type`, start and end dates, the announcement date, the name-change reason and the basis for the interval; `st_days_exchange_list` is the number of days the interval covers in the exchange list, useful for checking completeness.",
            "kw": ["China A-share ST history", "*ST status intervals parquet",
                   "special treatment stocks", "ST removal data"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "区间可能与名称变更记录重叠或相邻；做逐日标记时要按日期判定，不要假设互斥。",
                "`ann_date` 是公告日，可能等于或早于生效日；`interval_basis` 说明区间来源。",
                "交易所名单天数与区间天数不一致时，表内保留两列，便于自行选择口径。",
                "本表不替代风险警示公告原文，极端情况下以公告为准。",
            ],
            "en": [
                "Intervals can overlap or abut name-change records; evaluate by date instead of assuming exclusivity.",
                "`ann_date` is the announcement date and may precede the effective date; `interval_basis` records the source of the interval.",
                "Where exchange-list days and interval days differ, both columns are kept so you can choose a convention.",
                "This table is not a substitute for the original risk-warning notices.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("st_type", "string", "—", "`ST` / `*ST`", "—", "`ST` / `*ST`"),
            S("start_date", "date32", "日期", "区间开始", "date", "Interval start"),
            S("end_date", "date32", "日期", "区间结束", "date", "Interval end"),
            S("start_uncertainty_days", "int32", "天", "开始边界可能误差", "days", "Possible start-boundary error"),
            S("end_uncertainty_days", "int32", "天", "结束边界可能误差", "days", "Possible end-boundary error"),
            S("ann_date", "date32", "日期", "公告日", "date", "Announcement date"),
            S("change_reason", "string", "—", "变更原因", "—", "Change reason"),
            S("days_in_interval", "int32", "天", "区间天数", "days", "Days in interval"),
            S("st_days_exchange_list", "int32", "天", "交易所名单天数", "days", "Days in exchange list"),
            S("interval_basis", "string", "—", "区间依据", "—", "Interval basis"),
        ],
        "example": """import polars as pl

st = pl.read_parquet("reference/st_history.parquet")
one = st.filter(pl.col("symbol") == "600000.XSHG").sort("start_date")
print(one)""",
    },
    {
        "id": "price-limits",
        "kind": "ref",
        "prefix": "reference/price_limits/",
        "path": "reference/price_limits/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "年度文件",
        "range_hint": ("2011-01-04", "2026-12-10"),
        "zh": {
            "name": "涨跌停价（2011–2026）",
            "seo_title": "A股 涨跌停价 历史数据 下载 parquet 涨停 跌停 价格",
            "desc": "A 股逐日涨跌停价表，2011-01-04 起，每个日线 bar 一行；含官方价、规则计算价与 limit_basis，不用价格反推。",
            "intro": "`reference/price_limits/` 按年保存逐日涨跌停价，2011–2026 共 16 个文件，每个日线 bar 一行（行数与 `stock/1d` 逐行对应）。每行给出前收盘参考价、涨跌停比例、上限与下限，并保留规则计算值与 `limit_basis`（`official` / `computed` / `none`），可以据此区分交易所公布价和按规则推算的价格。",
            "kw": ["A股 涨跌停价 下载", "涨停价 跌停价 parquet", "A股 涨跌停 历史数据",
                   "limit up limit down A-share"],
        },
        "en": {
            "name": "Daily price limits (2011–2026)",
            "seo_title": "China A-share daily price limit data download parquet limit up limit down",
            "desc": "Daily limit-up and limit-down prices for China A-shares from 2011-01-04, one row per daily bar, with official and rule-computed values plus limit_basis.",
            "intro": "`reference/price_limits/` stores daily price limits by year: 16 files for 2011–2026, one row per daily bar (its row count matches `stock/1d` row for row). Each row provides the reference previous close, the limit rate, and upper and lower limits, while retaining rule-computed values and `limit_basis` (`official` / `computed` / `none`) so official and derived prices stay distinguishable.",
            "kw": ["China A-share price limits", "limit up limit down parquet",
                   "daily price limit history", "A-share limit bands"],
        },
        "update": {
            "zh": "随发布更新；年度文件为 `sealed`。",
            "en": "Updated with releases; yearly files are `sealed`.",
        },
        "caveats": {
            "zh": [
                "`limit_basis` 区分 `official`（交易所公布）、`computed`（按规则计算）和 `none`（当日无涨跌停约束）；不要从价格反推。",
                "交易所标注无涨跌停的交易日不发布价格带，不会用占位价填充。",
                "`limit_rate` 是小数（0.1 表示 10%），不是百分数。",
                "`is_st_used` 表示计算时是否按 ST 规则；`limit_up_computed` / `limit_down_computed` 保留规则值，便于对照官方值。",
                "北交所 `is_pre_bse_listing` 标记原精选层阶段的行，回测需按需排除。",
            ],
            "en": [
                "`limit_basis` separates `official` exchange values, `computed` rule values and `none` (no limit that day); never infer limits from prices.",
                "Days the exchange marks as unlimited carry no price band instead of a placeholder.",
                "`limit_rate` is a fraction (0.1 means 10%), not a percentage.",
                "`is_st_used` records whether ST rules applied; `limit_up_computed` / `limit_down_computed` keep the rule values for comparison with official ones.",
                "For BSE names, `is_pre_bse_listing` marks rows from the former select-tier phase.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("ref_prev_close", "double", "元", "涨跌停计算的参考前收", "CNY", "Reference previous close"),
            S("limit_rate", "double", "小数", "0.1 表示 10%", "fraction", "0.1 means 10%"),
            S("limit_up", "double", "元", "涨停价", "CNY", "Limit-up price"),
            S("limit_down", "double", "元", "跌停价", "CNY", "Limit-down price"),
            S("limit_up_computed", "double", "元", "按规则计算的涨停价", "CNY", "Rule-computed limit-up"),
            S("limit_down_computed", "double", "元", "按规则计算的跌停价", "CNY", "Rule-computed limit-down"),
            S("rule_id", "string", "—", "适用规则标识", "—", "Applicable rule id"),
            S("is_st_used", "bool", "—", "是否按 ST 规则", "—", "Whether ST rules applied"),
            S("hit_up", "bool", "—", "当日是否触及涨停", "—", "Touched limit-up"),
            S("hit_down", "bool", "—", "当日是否触及跌停", "—", "Touched limit-down"),
            S("close_at_up", "bool", "—", "是否收在涨停", "—", "Closed at limit-up"),
            S("close_at_down", "bool", "—", "是否收在跌停", "—", "Closed at limit-down"),
            S("ref_prev_close_method", "string", "—", "参考前收取值方法", "—", "Reference-close method"),
            S("is_pre_bse_listing", "bool", "—", "是否北交所原精选层阶段", "—", "Pre-BSE-listing phase"),
            S("limit_uncertain", "bool", "—", "涨跌停口径是否不确定", "—", "Limit basis uncertain"),
            S("limit_basis", "string", "—", "`official` / `computed` / `none`", "—", "`official` / `computed` / `none`"),
        ],
        "example": """import polars as pl

lim = pl.scan_parquet("reference/price_limits/*.parquet")
one = (lim.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 1, 1)))
          .collect())
print(one.head())""",
    },
    {
        "id": "share-capital",
        "kind": "ref",
        "exact": "reference/share_capital.parquet",
        "path": "reference/share_capital.parquet",
        "coverage": "file",
        "range_hint": ("2008-12-25", "2026-09-30"),
        "range_note": {"zh": "`ann_date` 口径", "en": "`ann_date` basis"},
        "zh": {
            "name": "股本变更事件（PIT）",
            "seo_title": "A股 股本 变更 历史 数据 下载 parquet point-in-time",
            "desc": "A 股股本变更事件表，394,914 行，含公告日、可用日与变更日；按 available_date <= t 取当时可见版本，避免未来信息。",
            "intro": "`reference/share_capital.parquet` 是 394,914 条股本变更事件，覆盖 2008-12-25 至 2026-09-30（`ann_date` 口径）。它保留 `ann_date`（公告日）、`available_date`（公告后首个交易日）和 `change_date`（生效日），总股本、流通股本、自由流通股本与限售股本以股为单位分开记录。",
            "kw": ["A股 股本 数据 下载", "股本变更 事件 parquet", "PIT 股本 数据",
                   "流通股本 总股本 历史"],
        },
        "en": {
            "name": "Share-capital change events (PIT)",
            "seo_title": "China A-share share capital change history parquet point-in-time",
            "desc": "A-share share-capital change events, 394,914 rows, with announcement, available and change dates for point-in-time use via available_date <= t.",
            "intro": "`reference/share_capital.parquet` holds 394,914 share-capital change events from 2008-12-25 to 2026-09-30 (by `ann_date`). It keeps `ann_date` (announcement), `available_date` (first trading day after the announcement) and `change_date` (effective date), with total, float, free-float and restricted shares recorded separately in shares.",
            "kw": ["China A-share share capital history", "share capital events parquet",
                   "point-in-time share count", "float shares history"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "做 PIT 时用 `available_date <= t` 取当时可见版本，不要用公告日或报告期近似。",
                "`ann_after_change_days` 是公告日相对变更日的天数，可为负；`is_quarter_end_row` 标记季末补录行。",
                "B 股不在事件表中；需要全口径市值时请用 `reference/share_capital_daily/`。",
                "股本单位是股，不是万股或亿元；`basis` 说明行来源。",
            ],
            "en": [
                "For point-in-time use, filter with `available_date <= t`; do not approximate with the announcement date or a reporting period.",
                "`ann_after_change_days` is the announcement date relative to the change date and can be negative; `is_quarter_end_row` flags quarter-end rows.",
                "B shares are absent from the event table; use `reference/share_capital_daily/` for market-wide values.",
                "Share counts are in shares, not ten-thousands or billions; `basis` records the row source.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("change_date", "date32", "日期", "股本变更生效日", "date", "Effective change date"),
            S("ann_date", "date32", "日期", "公告日", "date", "Announcement date"),
            S("available_date", "date32", "日期", "公告后首个交易日", "date", "First trading day after announcement"),
            S("total_shares", "double", "股", "总股本", "shares", "Total shares"),
            S("float_shares", "double", "股", "流通股本", "shares", "Float shares"),
            S("free_float_shares", "double", "股", "自由流通股本", "shares", "Free-float shares"),
            S("restricted_shares", "double", "股", "限售股本", "shares", "Restricted shares"),
            S("ann_after_change_days", "int32", "天", "公告日相对变更日天数", "days", "Announcement offset from change date"),
            S("is_quarter_end_row", "bool", "—", "是否季末补录行", "—", "Quarter-end row flag"),
            S("basis", "string", "—", "行来源", "—", "Row basis"),
        ],
        "example": """import polars as pl

cap = pl.read_parquet("reference/share_capital.parquet")
t = pl.date(2024, 6, 28)
visible = cap.filter(pl.col("available_date") <= t)
one = (visible.filter(pl.col("symbol") == "600000.XSHG")
              .sort("available_date").tail(1))
print(one)""",
    },
    {
        "id": "share-capital-daily",
        "kind": "ref",
        "prefix": "reference/share_capital_daily/",
        "path": "reference/share_capital_daily/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "年度文件",
        "range_hint": ("2011-01-04", "2026-12-10"),
        "zh": {
            "name": "每日股本与市值",
            "seo_title": "A股 每日 总市值 流通市值 数据 下载 parquet 股本 换手率",
            "desc": "A 股每日股本与市值表，2011-01-04 至 2026-12-10，14,173,764 行；含总股本、流通股本、总市值、流通市值与自由流通换手率。",
            "intro": "`reference/share_capital_daily/` 按年给出每日股本与市值：2011–2026 共 16 个文件、14,173,764 行。一行是一只股票一个交易日，包含总股本、流通股本、自由流通股本、总市值、流通市值和自由流通换手率，适合做市值分组、加权与流动性过滤。",
            "kw": ["A股 每日市值 数据", "总市值 流通市值 parquet", "A股 换手率 历史",
                   "市值加权 回测 数据"],
        },
        "en": {
            "name": "Daily share capital and market value",
            "seo_title": "China A-share daily market cap data download parquet float shares turnover",
            "desc": "Daily share capital and market value for China A-shares, 2011-01-04 to 2026-12-10, 14,173,764 rows with total/float shares, market caps and free-float turnover.",
            "intro": "`reference/share_capital_daily/` provides daily share capital and market value by year: 16 files and 14,173,764 rows for 2011–2026. One row is one stock-day with total shares, float shares, free-float shares, total market cap, float market cap and free-float turnover, suited to size buckets, weighting and liquidity filters.",
            "kw": ["China A-share daily market cap", "market value parquet",
                   "float shares and turnover", "size factor data"],
        },
        "update": {
            "zh": "随发布更新；年度文件为 `sealed`。",
            "en": "Updated with releases; yearly files are `sealed`.",
        },
        "caveats": {
            "zh": [
                "`total_shares` / `float_shares` 单位为股，`total_mv` / `circ_mv` 单位为元。",
                "`turnover_rate_f` 是自由流通换手率，单位为百分数（1.42 表示 1.42%）。",
                "`basis` 固定为 `daily`；B 股与部分无行情证券可能缺席。",
                "市值由当日股本与价格计算，除权日附近可能出现口径跳变，做因子时建议先对齐复权因子。",
            ],
            "en": [
                "`total_shares` / `float_shares` are in shares; `total_mv` / `circ_mv` are in CNY.",
                "`turnover_rate_f` is free-float turnover in percent (1.42 means 1.42%).",
                "`basis` is `daily`; B shares and some securities without bars may be absent.",
                "Market values combine that day's share count and price, so values can jump around ex-dates; align adjustment factors before building factors.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("total_shares", "double", "股", "总股本", "shares", "Total shares"),
            S("float_shares", "double", "股", "流通股本", "shares", "Float shares"),
            S("free_float_shares", "double", "股", "自由流通股本", "shares", "Free-float shares"),
            S("total_mv", "double", "元", "总市值", "CNY", "Total market value"),
            S("circ_mv", "double", "元", "流通市值", "CNY", "Float market value"),
            S("turnover_rate_f", "double", "%", "自由流通换手率", "%", "Free-float turnover"),
            S("basis", "string", "—", "行来源，固定 `daily`", "—", "Row basis, `daily`"),
        ],
        "example": """import polars as pl

cap = pl.scan_parquet("reference/share_capital_daily/*.parquet")
one = (cap.filter((pl.col("symbol") == "000001.XSHE")
                  & (pl.col("date") == pl.date(2024, 6, 28)))
          .collect())
print(one)""",
    },
    {
        "id": "bse-code-map",
        "kind": "ref",
        "exact": "reference/bse_code_map.parquet",
        "path": "reference/bse_code_map.parquet",
        "coverage": "file",
        "zh": {
            "name": "北交所旧代码映射",
            "seo_title": "北交所 股票代码 迁移 83 87 920 映射 表 下载",
            "desc": "北交所旧代码到 920xxx 的映射表，337 对；含旧代码、备选旧代码、旧 symbol、简称、切换日、冲突标记与配对依据。",
            "intro": "`reference/bse_code_map.parquet` 提供 337 对北交所旧代码到现行 `920xxx` 代码的映射。每行给出旧代码与备选旧代码、旧 symbol、简称、切换日、`conflict` 标记和 `pair_basis`，用于把旧行情或旧持仓代码接到现行 `.XBSE` 代码上。",
            "kw": ["北交所 代码 映射", "新三板 代码 920 parquet",
                   "北交所 旧代码 迁移", "BSE code map"],
        },
        "en": {
            "name": "BSE legacy code map",
            "seo_title": "Beijing Stock Exchange legacy code to 920xxx mapping table download",
            "desc": "Mapping of 337 Beijing Stock Exchange legacy codes to current 920xxx codes, with old symbols, switch dates, conflict flags and pairing basis.",
            "intro": "`reference/bse_code_map.parquet` maps 337 legacy Beijing Stock Exchange codes to current `920xxx` codes. Each row gives the old code and an alternate, the old symbol, the short name, the switch date, a `conflict` flag and the `pair_basis`, so old quotes or positions can be linked to the current `.XBSE` code.",
            "kw": ["Beijing Stock Exchange code mapping", "BSE legacy codes 920xxx",
                   "NEEQ code migration", "BSE symbol map"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "`switch_date` 可能为空：并非每一对都能确定切换日。",
                "`pair_basis` 标明配对依据，`conflict` 为真实冲突标记；冲突行不要直接用于回测。",
                "映射只解决代码对应，不改变历史行情；旧代码阶段的行情仍按原代码存储。",
                "`pre_bse_cutoff_date` 在证券主表中，用于区分原精选层阶段。",
            ],
            "en": [
                "`switch_date` can be null because not every pair has a confirmed switch date.",
                "`pair_basis` records how a pair was established and `conflict` marks genuine conflicts; do not use conflicting rows directly in backtests.",
                "The map resolves codes only; it does not rewrite historical bars, which remain under the original code.",
                "`pre_bse_cutoff_date` lives in the securities master and separates the former select-tier phase.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "现行 `920xxx.XBSE`", "—", "Current `920xxx.XBSE`"),
            S("bse_code", "string", "—", "现行 6 位代码", "—", "Current 6-digit code"),
            S("old_code", "string", "—", "旧代码", "—", "Legacy code"),
            S("old_code_alt", "string", "—", "备选旧代码", "—", "Alternate legacy code"),
            S("old_symbol", "string", "—", "旧 symbol", "—", "Legacy symbol"),
            S("name", "string", "—", "证券简称", "—", "Short name"),
            S("switch_date", "date32", "日期", "代码切换日", "date", "Code switch date"),
            S("conflict", "bool", "—", "是否存在冲突", "—", "Conflict flag"),
            S("pair_basis", "string", "—", "配对依据", "—", "Pairing basis"),
        ],
        "example": """import polars as pl

bse = pl.read_parquet("reference/bse_code_map.parquet")
print(bse.filter(pl.col("conflict")).head())""",
    },
    {
        "id": "suspensions",
        "kind": "ref",
        "exact": "reference/suspensions.parquet",
        "path": "reference/suspensions.parquet",
        "coverage": "file",
        "range_hint": ("2026-10-08", "2026-12-04"),
        "zh": {
            "name": "停牌日表（增量期）",
            "seo_title": "A股 停牌 数据 2026 下载 parquet 停牌日 表",
            "desc": "A 股增量期全天停牌日表，2026-10-08 至 2026-12-04，228 行；列为 symbol、date、basis，与缺口分类表配合使用。",
            "intro": "`reference/suspensions.parquet` 记录增量期的全天停牌：228 行，覆盖 2026-10-08 至 2026-12-04。三列分别是证券代码、停牌日期和标记依据。2026-10 起分钟线不再为停牌股票伪造零成交 bar，因此这张表是判断“没有 bar 是停牌还是缺口”的第一手依据。",
            "kw": ["A股 停牌 数据 下载", "停牌日 parquet", "股票停牌 历史 2026",
                   "A股 停牌 缺口"],
        },
        "en": {
            "name": "Suspension days (incremental period)",
            "seo_title": "China A-share suspension days 2026 download parquet",
            "desc": "Full-day suspension records for the incremental period, 2026-10-08 to 2026-12-04, 228 rows, with symbol, date and basis columns.",
            "intro": "`reference/suspensions.parquet` records full-day suspensions in the incremental period: 228 rows from 2026-10-08 to 2026-12-04. Its three columns are the security code, the suspension date and the basis for the flag. From 2026-10 the 1-minute feed no longer fabricates zero-volume bars for suspended stocks, so this table is the first reference for telling a suspension apart from a data gap.",
            "kw": ["China A-share suspension data", "suspension days parquet",
                   "stock halt history 2026", "A-share bar gaps"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "`date` 以字符串存储（`YYYY-MM-DD`），读取后需要显式转日期。",
                "只覆盖 2026-10 起的增量期；2011–2026-09 的停牌以 1 分钟线里的零成交平盘 bar 表示。",
                "只记录全天停牌；盘中临时停牌不在本表。",
                "`basis` 当前为 `absent_from_bars`，表示依据是行情缺失与名单核对。",
            ],
            "en": [
                "`date` is stored as a string (`YYYY-MM-DD`); cast it explicitly after reading.",
                "Covers the incremental period from 2026-10 only; 2011–2026-09 suspensions appear as zero-volume flat 1-minute bars.",
                "Full-day suspensions only; intraday halts are not listed.",
                "`basis` is currently `absent_from_bars`, meaning the flag is based on missing bars checked against the roster.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("date", "string", "日期", "停牌日期，字符串 `YYYY-MM-DD`", "date", "Suspension date as a `YYYY-MM-DD` string"),
            S("basis", "string", "—", "标记依据", "—", "Basis for the flag"),
        ],
        "example": """import polars as pl

susp = (pl.read_parquet("reference/suspensions.parquet")
          .with_columns(pl.col("date").str.to_date()))
print(susp.head())""",
    },
    {
        "id": "stock-1m-gaps",
        "kind": "ref",
        "exact": "reference/stock_1m_gaps_2026-10_to_2026-12.parquet",
        "path": "reference/stock_1m_gaps_2026-10_to_2026-12.parquet",
        "coverage": "file",
        "range_hint": ("2026-10-08", "2026-12-07"),
        "zh": {
            "name": "1m 缺口分类（2026-10 起）",
            "seo_title": "A股 分钟线 缺口 分类 停牌 新股 数据 下载",
            "desc": "增量期 1 分钟线缺口分类表，2026-10-08 至 2026-12-07，492 行；标注停牌、上市前、首日短 bar 与末次出现后的可解释缺口。",
            "intro": "`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` 对增量期没有完整 241 根分钟线的证券-日给出分类：492 行，覆盖 2026-10-08 至 2026-12-07。分类包括全天停牌、上市前、首日短 bar 和末次出现之后，另有一列 `bars` 记录当日实际 bar 数，用来说明缺口是否可解释。",
            "kw": ["A股 分钟线 缺口", "1m 数据 缺口 分类 parquet",
                   "停牌 新股 首日 分钟线", "数据质量 缺口"],
        },
        "en": {
            "name": "1-minute gap classification (from 2026-10)",
            "seo_title": "China A-share 1-minute bar gap classification download parquet",
            "desc": "Gap classification for the incremental 1-minute data, 2026-10-08 to 2026-12-07, 492 rows covering suspensions, pre-IPO dates, short first days and post-last-seen dates.",
            "intro": "`reference/stock_1m_gaps_2026-10_to_2026-12.parquet` classifies security-days in the incremental period that lack a full 241-bar day: 492 rows from 2026-10-08 to 2026-12-07. Categories cover full-day suspension, pre-IPO, short first-day bars and dates after the last observation, while a `bars` column records how many bars actually exist.",
            "kw": ["China A-share minute bar gaps", "gap classification parquet",
                   "suspension and IPO first day", "data quality gaps"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "`date` 以字符串存储，读取后需转日期。",
                "492 条全部为可解释缺口，没有未解释的真实缺口；分类共 4 类，另用 `basis` 说明判断依据。",
                "只覆盖 2026-10-08 至 2026-12-07；更早的停牌用零成交 bar 表示，不在这张表里。",
                "这张表说明“为什么缺”，不能补出缺失的 bar。",
            ],
            "en": [
                "`date` is stored as a string and needs an explicit cast.",
                "All 492 rows are explainable gaps; there is no unexplained gap. Four categories are used, with `basis` recording how each was determined.",
                "Covers 2026-10-08 to 2026-12-07 only; earlier suspensions are represented by zero-volume bars and are not listed here.",
                "The table explains why a day is missing; it does not reconstruct missing bars.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("date", "string", "日期", "日期，字符串 `YYYY-MM-DD`", "date", "Date as a `YYYY-MM-DD` string"),
            S("bars", "int32", "根", "当日实际 bar 数", "bars", "Bars actually present"),
            S("classification", "string", "—", "缺口分类", "—", "Gap category"),
            S("basis", "string", "—", "判断依据", "—", "Basis for the classification"),
        ],
        "example": """import polars as pl

gaps = (pl.read_parquet("reference/stock_1m_gaps_2026-10_to_2026-12.parquet")
          .group_by("classification").len().sort("len", descending=True))
print(gaps)""",
    },
    {
        "id": "sw-member-2014",
        "kind": "ref",
        "exact": "reference/sw_member_2014.parquet",
        "path": "reference/sw_member_2014.parquet",
        "coverage": "file",
        "range_hint": ("1990-12-10", "2021-12-13"),
        "range_note": {"zh": "`in_date` .. `out_date` 口径", "en": "`in_date` .. `out_date` basis"},
        "zh": {
            "name": "申万行业归属 2014 版",
            "seo_title": "申万 行业分类 2014版 归属 历史 数据 下载 parquet",
            "desc": "申万 2014 版行业归属，6,175 行；含一级至三级行业代码与名称、纳入与移出日期、版本标记，与 2021 版不拼接。",
            "intro": "`reference/sw_member_2014.parquet` 是申万 2014 版行业归属表，6,175 行，包含一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`。它覆盖 1990-12-10 至 2021-12-13 的历史归属，`out_date` 为空表示当前仍属该行业。",
            "kw": ["申万 行业分类 2014", "股票 行业归属 历史 parquet",
                   "申万 一级 二级 三级 行业", "行业分类 回测 数据"],
        },
        "en": {
            "name": "SW industry membership, 2014 edition",
            "seo_title": "Shenwan industry classification 2014 membership history parquet",
            "desc": "Shenwan 2014 industry membership, 6,175 rows, with level-1 to level-3 codes and names, in/out dates and version marker; never concatenated with the 2021 edition.",
            "intro": "`reference/sw_member_2014.parquet` is the Shenwan 2014 industry membership table: 6,175 rows with level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. It covers historical membership from 1990-12-10 to 2021-12-13; a null `out_date` means the stock is still in that industry.",
            "kw": ["Shenwan industry classification 2014", "stock industry membership parquet",
                   "SW level 1 2 3 industries", "industry classification backtest"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "2014 版与 2021 版是两套分类，**不要拼接**；按日期选择其中一版使用。",
                "`out_date` 为右端包含；为空表示仍属该行业。",
                "一只股票在同一日期只应有一个三级行业；跨行业变更会表现为多段区间。",
                "行业分类本身会修订，历史归属以表内区间为准。",
            ],
            "en": [
                "The 2014 and 2021 editions are different taxonomies; do not concatenate them. Pick one by date.",
                "`out_date` is inclusive on the right; null means the stock is still in that industry.",
                "A stock should have one level-3 industry on any given date; reclassifications appear as multiple intervals.",
                "Industry taxonomies get revised; treat the intervals in this table as the historical record.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("l1_code", "string", "—", "一级行业代码", "—", "Level-1 code"),
            S("l1_name", "string", "—", "一级行业名称", "—", "Level-1 name"),
            S("l2_code", "string", "—", "二级行业代码", "—", "Level-2 code"),
            S("l2_name", "string", "—", "二级行业名称", "—", "Level-2 name"),
            S("l3_code", "string", "—", "三级行业代码", "—", "Level-3 code"),
            S("l3_name", "string", "—", "三级行业名称", "—", "Level-3 name"),
            S("in_date", "date32", "日期", "纳入日期", "date", "Membership start"),
            S("out_date", "date32", "日期", "移出日期（右端包含）", "date", "Membership end (inclusive)"),
            S("sw_version", "string", "—", "分类版本", "—", "Taxonomy version"),
        ],
        "example": """import polars as pl

sw = pl.read_parquet("reference/sw_member_2014.parquet")
one = sw.filter(pl.col("symbol") == "600000.XSHG").sort("in_date")
print(one)""",
    },
    {
        "id": "sw-member-2021",
        "kind": "ref",
        "exact": "reference/sw_member_2021.parquet",
        "path": "reference/sw_member_2021.parquet",
        "coverage": "file",
        "range_hint": ("1986-12-20", "2026-11-12"),
        "range_note": {"zh": "`in_date` .. `out_date` 口径", "en": "`in_date` .. `out_date` basis"},
        "zh": {
            "name": "申万行业归属 2021 版",
            "seo_title": "申万 行业分类 2021版 归属 历史 数据 下载 parquet",
            "desc": "申万 2021 版行业归属，7,766 行；含一级至三级行业代码与名称、纳入与移出日期、版本标记，与 2014 版不拼接。",
            "intro": "`reference/sw_member_2021.parquet` 是申万 2021 版行业归属表，7,766 行，列结构与 2014 版一致：一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`。2021 版自 2021-12-13 起生效，新增或拆分的行业会以更晚的 `in_date` 出现。",
            "kw": ["申万 行业分类 2021", "申万 行业 归属 下载",
                   "股票 行业 分类 parquet", "申万 2021 行业 回测"],
        },
        "en": {
            "name": "SW industry membership, 2021 edition",
            "seo_title": "Shenwan industry classification 2021 membership history parquet",
            "desc": "Shenwan 2021 industry membership, 7,766 rows, with level-1 to level-3 codes and names, in/out dates and version marker; never concatenated with the 2014 edition.",
            "intro": "`reference/sw_member_2021.parquet` is the Shenwan 2021 industry membership table: 7,766 rows with the same columns as the 2014 edition, namely level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. The 2021 edition takes effect from 2021-12-13, and newly created or split industries appear with a later `in_date`.",
            "kw": ["Shenwan industry classification 2021", "SW industry membership download",
                   "stock industry parquet", "industry taxonomy 2021"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "2021 版与 2014 版是两套分类，**不要拼接**；2014 版有效期约到 2021-12-10，2021 版从 2021-12-13 起。",
                "`out_date` 为右端包含；为空表示仍属该行业。",
                "2021 年后新设行业的历史归属不会倒推到 2021 年以前，早期区间的行业覆盖会比 2014 版稀。",
                "行业分类会持续修订，历史归属以表内区间为准。",
            ],
            "en": [
                "The 2021 and 2014 editions are different taxonomies; do not concatenate. The 2014 edition is valid to about 2021-12-10 and the 2021 edition starts on 2021-12-13.",
                "`out_date` is inclusive on the right; null means the stock is still in that industry.",
                "Industries created after 2021 are not back-filled before 2021, so early-period industry coverage is thinner than in the 2014 edition.",
                "The taxonomy keeps being revised; use the intervals in this table as the historical record.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("l1_code", "string", "—", "一级行业代码", "—", "Level-1 code"),
            S("l1_name", "string", "—", "一级行业名称", "—", "Level-1 name"),
            S("l2_code", "string", "—", "二级行业代码", "—", "Level-2 code"),
            S("l2_name", "string", "—", "二级行业名称", "—", "Level-2 name"),
            S("l3_code", "string", "—", "三级行业代码", "—", "Level-3 code"),
            S("l3_name", "string", "—", "三级行业名称", "—", "Level-3 name"),
            S("in_date", "date32", "日期", "纳入日期", "date", "Membership start"),
            S("out_date", "date32", "日期", "移出日期（右端包含）", "date", "Membership end (inclusive)"),
            S("sw_version", "string", "—", "分类版本", "—", "Taxonomy version"),
        ],
        "example": """import polars as pl

sw = pl.read_parquet("reference/sw_member_2021.parquet")
one = sw.filter(pl.col("symbol") == "000001.XSHE").sort("in_date")
print(one)""",
    },
    {
        "id": "chip-distribution",
        "kind": "ref",
        "prefix": "reference/chip_distribution_daily/",
        "path": "reference/chip_distribution_daily/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "年度文件",
        "range_hint": ("2018-01-02", "2026-12-11"),
        "zh": {
            "name": "筹码分布（2018–2026）",
            "seo_title": "A股 筹码分布 数据 下载 parquet 成本分布 获利比例",
            "desc": "A 股每日筹码分布，2018-01-02 至 2026-12-11，9,716,691 行；含成本分位、加权平均成本、历史高低位与获利比例。",
            "intro": "`reference/chip_distribution_daily/` 按年保存每日筹码分布，2018–2026 共 9 个文件、9,716,691 行。一行是一只股票一个交易日，包含历史成本区间、5 / 15 / 50 / 85 / 95 分位成本、加权平均成本和获利比例，适合做持仓成本与套牢盘相关的横截面研究。",
            "kw": ["A股 筹码分布 下载", "筹码 成本 分位 parquet", "获利比例 数据",
                   "股票 持仓成本 分布"],
        },
        "en": {
            "name": "Chip distribution (2018–2026)",
            "seo_title": "China A-share chip distribution data download parquet cost percentiles",
            "desc": "Daily chip distribution for China A-shares, 2018-01-02 to 2026-12-11, 9,716,691 rows with cost percentiles, weighted average cost and winner rate.",
            "intro": "`reference/chip_distribution_daily/` stores daily chip distribution by year: 9 files and 9,716,691 rows for 2018–2026. One row is one stock-day with the historical cost range, the 5/15/50/85/95 cost percentiles, the weighted average cost and the winner rate, useful for cross-sectional work on holding cost and trapped positions.",
            "kw": ["China A-share chip distribution", "cost percentile parquet",
                   "winner rate data", "holding cost distribution"],
        },
        "update": {
            "zh": "随发布更新；年度文件为 `sealed`。",
            "en": "Updated with releases; yearly files are `sealed`.",
        },
        "caveats": {
            "zh": [
                "**321 只代码没有对应的分布行**，即整只股票在该表中没有任何记录，不是空值行；做全市场对齐时需要 inner join 或自行标注缺失。",
                "`winner_rate` 是百分数；成本价与加权平均成本单位为元。",
                "数据从 2018 年开始，更早年份不可用。",
                "一行对应一只股票一个交易日，停牌或无分布的日期可能整行缺席。",
            ],
            "en": [
                "**321 codes have no distribution rows at all**; they are absent, not null. Use an inner join or mark the missing names when aligning to the full market.",
                "`winner_rate` is a percentage; cost prices and weighted average cost are in CNY.",
                "Coverage starts in 2018; earlier years are unavailable.",
                "One row per stock-day; dates with a suspension or no distribution may be missing entirely.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("his_low", "double", "元", "历史成本区间下限", "CNY", "Historical cost range low"),
            S("his_high", "double", "元", "历史成本区间上限", "CNY", "Historical cost range high"),
            S("cost_5pct", "double", "元", "5% 分位成本", "CNY", "5th-percentile cost"),
            S("cost_15pct", "double", "元", "15% 分位成本", "CNY", "15th-percentile cost"),
            S("cost_50pct", "double", "元", "50% 分位成本", "CNY", "Median cost"),
            S("cost_85pct", "double", "元", "85% 分位成本", "CNY", "85th-percentile cost"),
            S("cost_95pct", "double", "元", "95% 分位成本", "CNY", "95th-percentile cost"),
            S("weight_avg", "double", "元", "加权平均成本", "CNY", "Weighted average cost"),
            S("winner_rate", "double", "%", "获利比例", "%", "Winner rate"),
        ],
        "example": """import polars as pl

chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")
one = (chip.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 12, 1)))
          .collect())
print(one.head())""",
    },
    {
        "id": "share-unlock",
        "kind": "ref",
        "prefix": "reference/share_unlock_schedule/",
        "path": "reference/share_unlock_schedule/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "年度文件",
        "range_hint": ("2010-01-04", "2034-01-20"),
        "zh": {
            "name": "限售解禁（2010–2034）",
            "seo_title": "A股 限售解禁 数据 下载 parquet 解禁 股东 明细",
            "desc": "A 股限售解禁明细，2010-01-04 至 2034-01-20，5,372,532 行；按解禁日分年，一行一条持有人明细，含公告日、解禁数量与比例。",
            "intro": "`reference/share_unlock_schedule/` 按解禁年份保存限售解禁明细，2010–2034 共 25 个文件、5,372,532 行。一行是一条持有人明细，包含公告日、解禁日、解禁股数、解禁比例、股份类型和持有人名称。2027 年及以后属于公告计划，会随后续公告修订。",
            "kw": ["A股 限售解禁 下载", "解禁 时间表 parquet", "限售股 解禁 比例",
                   "解禁 股东 明细 数据"],
        },
        "en": {
            "name": "Share unlock schedule (2010–2034)",
            "seo_title": "China A-share restricted share unlock schedule download parquet",
            "desc": "Restricted-share unlock details for China A-shares, 2010-01-04 to 2034-01-20, 5,372,532 rows by unlock year, one row per holder with announcement and ratio.",
            "intro": "`reference/share_unlock_schedule/` stores unlock details by unlock year: 25 files and 5,372,532 rows for 2010–2034. One row is one holder detail with announcement date, unlock date, shares and ratio, share type and holder name. Years from 2027 onwards are announced plans and may be revised by later filings.",
            "kw": ["China A-share share unlock schedule", "restricted shares parquet",
                   "unlock ratio by holder", "lockup expiry data"],
        },
        "update": {
            "zh": "随发布更新；年度文件为 `sealed`，但未来年份的计划会随公告修订后重新发布。",
            "en": "Updated with releases; yearly files are `sealed`, but future-year plans are republished when later filings revise them.",
        },
        "caveats": {
            "zh": [
                "**462,811 行的 `ann_date` 为 null**，保留不插补；按 `ann_date <= t` 做 PIT 时这些行会被自然排除。",
                "同一解禁事件会在每条持有人记录上重复数量与比例；取事件口径请按 `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` 去重。",
                "2027 及以后是公告计划，并非既成事实；回测取当日可见版本需同时满足 `unlock_date >= t` 与 `ann_date <= t`。",
                "`unlock_ratio` 是百分数，`unlock_shares` 单位为股。",
            ],
            "en": [
                "**462,811 rows have a null `ann_date`** and are kept un-filled; a `ann_date <= t` point-in-time filter naturally drops them.",
                "An unlock event repeats shares and ratio on every holder row; deduplicate by `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` for event-level use.",
                "Years from 2027 are announced plans, not facts; to use the version visible at t, require both `unlock_date >= t` and `ann_date <= t`.",
                "`unlock_ratio` is a percentage and `unlock_shares` is in shares.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("ann_date", "date32", "日期", "公告日，可为 null", "date", "Announcement date, may be null"),
            S("unlock_date", "date32", "日期", "解禁日", "date", "Unlock date"),
            S("unlock_shares", "double", "股", "解禁股数", "shares", "Shares unlocking"),
            S("unlock_ratio", "double", "%", "解禁比例", "%", "Unlock ratio"),
            S("share_type", "string", "—", "股份类型", "—", "Share type"),
            S("holder_name", "string", "—", "持有人名称", "—", "Holder name"),
        ],
        "example": """import polars as pl

unlock = pl.scan_parquet("reference/share_unlock_schedule/*.parquet")
one = (unlock.filter((pl.col("symbol") == "600000.XSHG")
                   & (pl.col("unlock_date") >= pl.date(2024, 1, 1)))
           .collect())
print(one.head())""",
    },
    {
        "id": "shareholder-trades",
        "kind": "ref",
        "exact": "reference/shareholder_trades.parquet",
        "path": "reference/shareholder_trades.parquet",
        "coverage": "file",
        "range_hint": ("2010-01-04", "2026-12-10"),
        "zh": {
            "name": "股东增减持",
            "seo_title": "A股 股东 增减持 数据 下载 parquet 高管 增持 减持",
            "desc": "A 股股东增减持公告明细，2010-01-04 至 2026-12-10，355,258 行；含持有人类型、方向、变动股数、比例与均价。",
            "intro": "`reference/shareholder_trades.parquet` 收录 355,258 条股东增减持公告明细，覆盖 2010-01-04 至 2026-12-10。一行是一条公告明细，包含持有人名称与类型、增持或减持方向、变动股数、变动比例、变动后持股与持股比例、均价和总股本。",
            "kw": ["A股 股东增持 减持 数据", "高管 增减持 parquet",
                   "股东 变动 比例 历史", "增持 减持 公告 明细"],
        },
        "en": {
            "name": "Shareholder increases and decreases",
            "seo_title": "China A-share shareholder increase decrease data download parquet",
            "desc": "Shareholder increase/decrease filings for China A-shares, 2010-01-04 to 2026-12-10, 355,258 rows with holder type, direction, shares, ratios and average price.",
            "intro": "`reference/shareholder_trades.parquet` contains 355,258 shareholder increase/decrease filing details from 2010-01-04 to 2026-12-10. One row is one filing detail with the holder name and type, the direction (`increase` or `decrease`), shares and ratio changed, post-trade holdings and ratio, average price and total shares.",
            "kw": ["China A-share shareholder trades", "insider buying selling parquet",
                   "shareholder ratio changes", "increase decrease filings"],
        },
        "update": {
            "zh": "随发布更新；单文件，状态为 `sealed`。",
            "en": "Updated with releases; single file, `sealed`.",
        },
        "caveats": {
            "zh": [
                "`change_ratio` / `after_ratio` 为百分数，`change_shares` / `after_shares` / `total_shares` 单位为股。",
                "`avg_price` 可为 null（公告未披露均价）；不要用 0 填补。",
                "一行是一条公告明细，不是一天一只股票一行；聚合时注意同一公告可能包含多条持有人记录。",
                "按公告日做 PIT 时应使用 `ann_date <= t`，公告日之后的实际成交信息不在本表。",
            ],
            "en": [
                "`change_ratio` / `after_ratio` are percentages; `change_shares` / `after_shares` / `total_shares` are in shares.",
                "`avg_price` can be null when no average price was disclosed; do not fill it with zero.",
                "One row is one filing detail, not one stock-day; a filing may contain several holder rows.",
                "For point-in-time use, filter with `ann_date <= t`; actual post-filing executions are not in this table.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
            S("ann_date", "date32", "日期", "公告日", "date", "Announcement date"),
            S("holder_name", "string", "—", "持有人名称", "—", "Holder name"),
            S("holder_type", "string", "—", "持有人类型", "—", "Holder type"),
            S("direction", "string", "—", "`increase` / `decrease`", "—", "`increase` / `decrease`"),
            S("change_shares", "double", "股", "变动股数", "shares", "Shares changed"),
            S("change_ratio", "double", "%", "变动比例", "%", "Ratio changed"),
            S("after_shares", "double", "股", "变动后持股", "shares", "Holding after the change"),
            S("after_ratio", "double", "%", "变动后持股比例", "%", "Holding ratio after"),
            S("avg_price", "double", "元", "成交均价，可为 null", "CNY", "Average price, may be null"),
            S("total_shares", "double", "股", "总股本", "shares", "Total shares"),
        ],
        "example": """import polars as pl

tr = pl.read_parquet("reference/shareholder_trades.parquet")
one = tr.filter(pl.col("symbol") == "600000.XSHG").sort("ann_date")
print(one.tail())""",
    },
]
