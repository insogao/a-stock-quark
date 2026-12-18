"""Reference-table page metadata.

Counts and dates are `{ds_*}` tokens filled from the manifest by build_site.py;
`notes` are neutral usage conventions for the machine-readable files.
"""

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
            "name": "交易日历（{ds_y0}–{ds_y1}）",
            "seo_title": "A 股交易日历数据下载（{ds_y0}–{ds_y1}，Parquet）",
            "desc": "A 股交易日历，{ds_start} 至 {ds_end}，{ds_rows} 个开市日，含前一个与后一个开市日，回测对齐调仓日一步到位。",
            "intro": "`reference/trade_calendar.parquet` 列出 {ds_start} 至 {ds_end} 的全部 {ds_rows} 个开市日，每行同时给出前一个和后一个开市日，回测中对齐调仓日、计算持有期、补齐日期都很方便；已包含交易所公布的未来休市安排。",
            "kw": ["A股 交易日历 下载", "交易日历 parquet", "回测 调仓日 日历",
                   "A股 历史开市日", "A股 休市安排"],
        },
        "en": {
            "name": "Trading calendar ({ds_y0}–{ds_y1})",
            "seo_title": "China A-share trading calendar download ({ds_y0}–{ds_y1}, Parquet)",
            "desc": "China A-share trading calendar, {ds_start} to {ds_end}: {ds_rows} open days with the previous and next open day, ready for backtest alignment.",
            "intro": "`reference/trade_calendar.parquet` lists all {ds_rows} open days from {ds_start} to {ds_end}, each with the previous and next open day, which makes rebalance alignment, holding periods and date completion simple. The exchange's published future holiday schedule is included.",
            "kw": ["China A-share trading calendar download", "China stock market open days parquet",
                   "backtest rebalance calendar", "SSE SZSE holiday schedule"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "每行是一个开市日；未来日期来自交易所公布的休市安排，回测时配合 `date <= t` 使用。",
                "`prev_open` / `next_open` 在首尾日期为空。",
            ],
            "en": [
                "One row per open day; future dates come from the exchange's published schedule, so pair them with `date <= t` in backtests.",
                "`prev_open` / `next_open` are null at the first and last dates.",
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
        "range_note": {"zh": "按上市日 `list_date` 统计；含已退市证券。", "en": "By listing date `list_date`; delisted names included."},
        "zh": {
            "name": "证券主表（含退市）",
            "seo_title": "A股 证券主表 股票列表 含退市 上市日 退市日 下载 parquet",
            "desc": "A 股证券主表，{ds_rows} 只（含退市），覆盖 1990 年开市以来的上市与退市记录；列出交易所、板块、上市日、退市日、首末行情日与北交所专用列。",
            "intro": "`reference/securities_master.parquet` 收录 {ds_rows} 只 A 股，已退市的公司一个不少。除代码、交易所和板块外，还给出上市日、退市日、首末行情日期、最新简称，以及北交所专用的 `pre_bse_cutoff_date` 与 `neeq_select_date`。做全市场回测时，用它确定股票池和每只股票的存续区间。",
            "kw": ["A股 股票列表 含退市", "A股 退市股票 历史数据", "证券主表 上市日 退市日 parquet",
                   "无幸存者偏差 股票池", "北交所 证券主表"],
        },
        "en": {
            "name": "Securities master (including delisted)",
            "seo_title": "China A-share securities master list, listing and delisting dates parquet",
            "desc": "Master table of {ds_rows} China A-shares including delisted names, covering listings and delistings since the market opened in 1990, with exchange, board, listing and delisting dates, first/last bar dates and BSE columns.",
            "intro": "`reference/securities_master.parquet` lists {ds_rows} A-shares with every delisted name included. Beyond code, exchange and board, it gives listing and delisting dates, first and last bar dates, the latest short name, and the BSE-specific `pre_bse_cutoff_date` and `neeq_select_date`. Use it to define the universe and each stock's lifespan in a full-market backtest.",
            "kw": ["China A-share stock list including delisted", "survivorship-bias-free China A-share universe",
                   "A-share listing delisting dates parquet", "China securities master"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "上市日依据见 `list_date_basis`；`list_date_is_first_bar` 标记上市日是否等于首根行情日。",
                "北交所股票在 `pre_bse_cutoff_date` 之前属于原精选层 / 新三板阶段，可按该列筛选。",
                "`delist_date` 为空表示仍在上市；退市原因见 `delist_reason_class` / `delist_reason_title`。",
                "简称为最新值，历史简称见 `reference/name_history.parquet`。",
            ],
            "en": [
                "The listing-date basis is in `list_date_basis`; `list_date_is_first_bar` flags whether it equals the first bar date.",
                "BSE rows before `pre_bse_cutoff_date` belong to the former select-tier / NEEQ phase; filter on that column.",
                "A null `delist_date` means still listed; the reason is in `delist_reason_class` / `delist_reason_title`.",
                "The short name is the latest value; historical names are in `reference/name_history.parquet`.",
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
        "zh": {
            "name": "证券简称变更",
            "seo_title": "A股 证券简称 变更历史 下载 parquet 股票改名记录",
            "desc": "A 股证券简称变更记录，{ds_rows} 行，2010 年起；每行给出简称与首次 / 末次出现日期，并标注区间边界的误差天数。",
            "intro": "`reference/name_history.parquet` 记录每只证券用过的简称及其使用区间，共 {ds_rows} 行。`first_seen` / `last_seen` 是该简称首次和末次出现的日期，`boundary_uncertainty_days` 给出边界的误差天数，适合识别 ST 改名、更名重组等事件。",
            "kw": ["A股 股票改名 历史", "证券简称 变更记录 parquet",
                   "股票 曾用名 数据", "ST 改名 历史"],
        },
        "en": {
            "name": "Security short-name history",
            "seo_title": "China A-share stock name change history download parquet",
            "desc": "Short-name history for China A-shares since 2010: {ds_rows} rows with first and last seen dates and a boundary-uncertainty field.",
            "intro": "`reference/name_history.parquet` records every short name a security has used and when, {ds_rows} rows in total. `first_seen` / `last_seen` are the first and last dates the name appeared, and `boundary_uncertainty_days` gives the boundary tolerance, useful for spotting ST renames and restructurings.",
            "kw": ["China A-share name change history", "stock short name history parquet",
                   "former stock names", "ST name changes"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "区间按简称实际出现日期记录，边界误差见 `boundary_uncertainty_days`。",
                "一只证券可以有多行；做逐日面板时按日期选取。",
            ],
            "en": [
                "Windows follow the dates a name was observed; the tolerance is in `boundary_uncertainty_days`.",
                "A security can have several rows; pick by date for a daily panel.",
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
        "zh": {
            "name": "ST 状态区间",
            "seo_title": "A股 ST 股票 历史 区间 数据 下载 parquet *ST 风险警示",
            "desc": "A 股 ST / *ST 状态区间表，{ds_start} 至 {ds_end}，{ds_rows} 段；含公告日、区间依据、区间天数与交易所名单核对天数。",
            "intro": "`reference/st_history.parquet` 给出 {ds_rows} 段 ST / *ST 状态区间，覆盖 {ds_start} 至 {ds_end}。每段包含 `st_type`、起止日期、公告日、变更原因和区间依据；`st_days_exchange_list` 是该区间在交易所名单中的天数，可直接用来核对区间完整性。",
            "kw": ["A股 ST股票 历史", "*ST 风险警示 区间 parquet",
                   "ST 摘帽 数据", "A股 特别处理 历史"],
        },
        "en": {
            "name": "ST status intervals",
            "seo_title": "China A-share ST and *ST status history download parquet",
            "desc": "ST / *ST status intervals for China A-shares, {ds_start} to {ds_end}: {ds_rows} intervals with announcement date, basis, day counts and exchange-list reconciliation.",
            "intro": "`reference/st_history.parquet` holds {ds_rows} ST / *ST status intervals from {ds_start} to {ds_end}. Each interval carries `st_type`, start and end dates, the announcement date, the change reason and the interval basis; `st_days_exchange_list` counts the days the interval appears in the exchange list, a direct completeness check.",
            "kw": ["China A-share ST history", "*ST status intervals parquet",
                   "special treatment stocks", "ST removal data"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "逐日标记时按日期判定区间。",
                "`ann_date` 为公告日；`interval_basis` 说明区间来源。",
                "区间天数与交易所名单天数分列保存。",
            ],
            "en": [
                "Evaluate intervals by date for daily flags.",
                "`ann_date` is the announcement date; `interval_basis` records the source.",
                "Interval days and exchange-list days are kept in separate columns.",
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
one = st.filter(pl.col("symbol") == "600234.XSHG").sort("start_date")
print(one)""",
    },
    {
        "id": "price-limits",
        "kind": "ref",
        "prefix": "reference/price_limits/",
        "path": "reference/price_limits/<YYYY>.parquet",
        "coverage": "years",
        "range_hint": ("2011-01-04", "2026-12-10"),
        "zh": {
            "name": "涨跌停价（{ds_y0}–{ds_y1}）",
            "seo_title": "A股 涨跌停价 历史数据 下载 parquet 涨停 跌停 价格",
            "desc": "A 股逐日涨跌停价，{ds_start} 至 {ds_end}，{ds_rows} 行；含交易所公布价、规则计算价与 limit_basis，可直接判断涨停、跌停与封板。",
            "intro": "`reference/price_limits/` 按年保存逐日涨跌停价，在已覆盖的交易日内与 `stock/1d` 逐行一一对应。每行给出参考前收、涨跌停比例、涨停价与跌停价，并标出当日是否触及或收在涨跌停；`limit_basis`（`official` / `computed` / `none`）区分交易所公布价和按规则计算的价格。",
            "kw": ["A股 涨跌停价 下载", "涨停价 跌停价 parquet", "A股 涨跌停 历史数据",
                   "A股 封板 涨停 回测数据"],
        },
        "en": {
            "name": "Daily price limits ({ds_y0}–{ds_y1})",
            "seo_title": "China A-share daily price limit data download parquet limit up limit down",
            "desc": "Daily limit-up and limit-down prices for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows with official and rule-computed values plus limit_basis, ready for limit-hit analysis.",
            "intro": "`reference/price_limits/` stores daily price limits by year, matching `stock/1d` row for row over the trading days it covers. Each row gives the reference previous close, the limit rate, the upper and lower limits and flags for touching or closing at a limit; `limit_basis` (`official` / `computed` / `none`) separates exchange-published and rule-computed prices.",
            "kw": ["China A-share daily price limits download", "limit-up limit-down parquet",
                   "China stock price limit bands history", "A-share daily limit flags"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`limit_basis`：`official` 交易所公布、`computed` 按规则计算、`none` 当日无涨跌停限制。",
                "`limit_rate` 为小数（0.1 表示 10%）。",
                "`is_st_used` 表示是否按 ST 规则；`limit_up_computed` / `limit_down_computed` 为规则计算值。",
                "北交所 `is_pre_bse_listing` 标记原精选层阶段的行。",
            ],
            "en": [
                "`limit_basis`: `official` exchange value, `computed` rule value, `none` no limit that day.",
                "`limit_rate` is a fraction (0.1 means 10%).",
                "`is_st_used` records whether ST rules applied; `limit_up_computed` / `limit_down_computed` hold the rule values.",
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
        "range_note": {"zh": "按公告日 `ann_date` 统计", "en": "By announcement date `ann_date`"},
        "zh": {
            "name": "股本变更事件（按公告时点取数）",
            "seo_title": "A 股股本变更历史数据下载：按公告时点取数，避免未来信息（Parquet）",
            "desc": "A 股股本变更事件，{ds_rows} 行，含公告日、可用日与生效日；用 available_date <= 当天 取当时已公开的股本，回测不引入未来信息。",
            "intro": "`reference/share_capital.parquet` 收录 {ds_rows} 条股本变更事件。每条同时保留 `ann_date`（公告日）、`available_date`（公告后首个交易日）和 `change_date`（生效日），总股本、流通股本、自由流通股本与限售股本以股为单位分列。回测时用 `available_date <= 当天日期` 筛选，就只会用到当时已经公开的数据（point-in-time）。",
            "kw": ["A股 股本 数据 下载", "股本变更 事件 parquet", "PIT 股本 数据",
                   "流通股本 总股本 历史"],
        },
        "en": {
            "name": "Share-capital change events (point-in-time)",
            "seo_title": "China A-share share capital change history, point-in-time ready (Parquet)",
            "desc": "A-share share-capital change events, {ds_rows} rows, with announcement, available and effective dates; filter with available_date <= t to use only what was public at the time.",
            "intro": "`reference/share_capital.parquet` holds {ds_rows} share-capital change events. Each keeps `ann_date` (announcement), `available_date` (first trading day after the announcement) and `change_date` (effective date), with total, float, free-float and restricted shares in shares. Filter with `available_date <= t` in a backtest to use only data that was public at the time (point-in-time).",
            "kw": ["China A-share share capital history", "share capital events parquet",
                   "point-in-time share count", "float shares history"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "按公告时点取数：用 `available_date <= t`。",
                "`ann_after_change_days` 是公告日相对生效日的天数，可为负；`is_quarter_end_row` 标记季末行。",
                "全口径每日股本与市值见 `reference/share_capital_daily/`。",
                "股本单位为股；`basis` 说明行来源。",
            ],
            "en": [
                "Point-in-time: filter with `available_date <= t`.",
                "`ann_after_change_days` is the announcement offset from the change date and can be negative; `is_quarter_end_row` flags quarter-end rows.",
                "Daily market-wide share counts and values are in `reference/share_capital_daily/`.",
                "Shares are in shares; `basis` records the row source.",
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
        "range_hint": ("2011-01-04", "2026-12-10"),
        "zh": {
            "name": "每日股本与市值",
            "seo_title": "A股 每日 总市值 流通市值 数据 下载 parquet 股本 换手率",
            "desc": "A 股每日股本与市值，{ds_start} 至 {ds_end}，{ds_rows} 行；含总股本、流通股本、总市值、流通市值与自由流通换手率。",
            "intro": "`reference/share_capital_daily/` 按年给出每只股票每个交易日的股本与市值：总股本、流通股本、自由流通股本、总市值、流通市值和自由流通换手率，市值分组、市值加权和流动性筛选一张表搞定。",
            "kw": ["A股 每日市值 数据", "总市值 流通市值 parquet", "A股 换手率 历史",
                   "市值加权 回测 数据"],
        },
        "en": {
            "name": "Daily share capital and market value",
            "seo_title": "China A-share daily market cap data download parquet float shares turnover",
            "desc": "Daily share capital and market value for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows with total/float shares, market caps and free-float turnover.",
            "intro": "`reference/share_capital_daily/` gives share capital and market value for every stock-day by year: total, float and free-float shares, total and float market cap, and free-float turnover, everything needed for size buckets, cap weighting and liquidity filters in one table.",
            "kw": ["China A-share daily market cap", "market value parquet",
                   "float shares and turnover", "size factor data"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`total_shares` / `float_shares` 单位为股，`total_mv` / `circ_mv` 单位为元。",
                "`turnover_rate_f` 为百分数（1.42 表示 1.42%）。",
                "`basis` 固定为 `daily`。",
            ],
            "en": [
                "`total_shares` / `float_shares` are in shares; `total_mv` / `circ_mv` in CNY.",
                "`turnover_rate_f` is a percentage (1.42 means 1.42%).",
                "`basis` is `daily`.",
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
            "desc": "北交所旧代码到 920xxx 的映射表，{ds_rows} 对；含旧代码、备选旧代码、旧 symbol、简称、切换日与配对依据。",
            "intro": "`reference/bse_code_map.parquet` 提供 {ds_rows} 对北交所旧代码到现行 `920xxx` 代码的映射，每行给出旧代码与备选旧代码、旧 symbol、简称、切换日、`conflict` 标记和 `pair_basis`，旧行情、旧持仓的代码一查就能接到现行 `.XBSE` 代码上。",
            "kw": ["北交所 代码 映射", "北交所 83 87 转 920 parquet",
                   "北交所 旧代码 迁移", "新三板 北交所 代码对照"],
        },
        "en": {
            "name": "BSE legacy code map",
            "seo_title": "Beijing Stock Exchange legacy code to 920xxx mapping table download",
            "desc": "Mapping of {ds_rows} Beijing Stock Exchange legacy codes to current 920xxx codes, with old symbols, switch dates and pairing basis.",
            "intro": "`reference/bse_code_map.parquet` maps {ds_rows} legacy Beijing Stock Exchange codes to current `920xxx` codes. Each row gives the old code and an alternate, the old symbol, the short name, the switch date, a `conflict` flag and the `pair_basis`, so old quotes or positions link straight to the current `.XBSE` code.",
            "kw": ["Beijing Stock Exchange legacy code map", "BSE 920xxx code migration parquet",
                   "NEEQ to BSE symbol mapping", "China BSE historical stock codes"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`pair_basis` 为配对依据，`conflict` 为冲突标记。",
                "原精选层阶段的切分日见证券主表的 `pre_bse_cutoff_date`。",
            ],
            "en": [
                "`pair_basis` records the pairing basis and `conflict` flags conflicts.",
                "The select-tier cutoff is `pre_bse_cutoff_date` in the securities master.",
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
            "name": "停牌日表（2026-10 起）",
            "seo_title": "A股 停牌 数据 2026 下载 parquet 停牌日 表",
            "desc": "A 股全天停牌日表，{ds_start} 至 {ds_end}，{ds_rows} 行；列为 symbol、date、basis，与分钟线缺口分类表配合使用。",
            "intro": "`reference/suspensions.parquet` 记录 2026-10 起的全天停牌日，三列分别是证券代码、停牌日期和标记依据。配合分钟线缺口分类表，可以把每一个没有 K 线的证券-日都解释清楚。",
            "kw": ["A股 停牌 数据 下载", "停牌日 parquet", "股票停牌 历史 2026",
                   "A股 停牌 缺口"],
        },
        "en": {
            "name": "Suspension days (from 2026-10)",
            "seo_title": "China A-share suspension days 2026 download parquet",
            "desc": "Full-day suspension days for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows with symbol, date and basis, used together with the minute-gap classification.",
            "intro": "`reference/suspensions.parquet` lists full-day suspensions from 2026-10 in three columns: security code, suspension date and the basis for the flag. Together with the minute-gap classification, every security-day without bars is accounted for.",
            "kw": ["China A-share suspension data", "suspension days parquet",
                   "stock halt history 2026", "A-share bar gaps"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`date` 以字符串 `YYYY-MM-DD` 存储，读取后用 `.str.to_date()` 转换。",
                "2026-09 及以前的停牌以 1 分钟线中的零成交平盘 K 线表示。",
            ],
            "en": [
                "`date` is stored as a `YYYY-MM-DD` string; convert with `.str.to_date()`.",
                "Suspensions up to 2026-09 appear as zero-volume flat 1-minute bars.",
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
        "exact": "reference/stock_1m_gaps.parquet",
        "path": "reference/stock_1m_gaps.parquet",
        "coverage": "file",
        "range_hint": ("2026-10-08", "2026-12-07"),
        "zh": {
            "name": "1 分钟线缺口分类（2026-10 起）",
            "seo_title": "A股 分钟线 缺口 分类 停牌 新股 数据 下载",
            "desc": "1 分钟线缺口分类表，{ds_start} 至 {ds_end}，{ds_rows} 行，全部为可解释缺口：停牌、上市前、上市首日与末次出现之后。",
            "intro": "`reference/stock_1m_gaps.parquet` 对 2026-10 起不足 241 根分钟线的证券-日逐一分类，{ds_rows} 行全部有明确解释：全天停牌、上市前、上市首日与末次出现之后，`bars` 列记录当日实际 K 线根数。",
            "kw": ["A股 分钟线 缺口", "1m 数据 缺口 分类 parquet",
                   "停牌 新股 首日 分钟线", "数据质量 缺口"],
        },
        "en": {
            "name": "1-minute gap classification (from 2026-10)",
            "seo_title": "China A-share 1-minute bar gap classification download parquet",
            "desc": "Classification of 1-minute gaps, {ds_start} to {ds_end}: {ds_rows} rows, every one explained as a suspension, pre-listing, listing day or post-last-seen date.",
            "intro": "`reference/stock_1m_gaps.parquet` classifies every security-day from 2026-10 with fewer than 241 minute bars. All {ds_rows} rows are explained: full-day suspension, pre-listing, listing day or after the last appearance, and a `bars` column records how many bars the day has.",
            "kw": ["China A-share minute bar gaps", "gap classification parquet",
                   "suspension and IPO first day", "data quality gaps"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`date` 以字符串存储，读取后转日期。",
                "分类共 4 类，`basis` 说明判断依据。",
            ],
            "en": [
                "`date` is stored as a string; cast after reading.",
                "Four categories, with `basis` recording how each was determined.",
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

gaps = (pl.read_parquet("reference/stock_1m_gaps.parquet")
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
        "range_note": {"zh": "按 `in_date` .. `out_date` 统计", "en": "By `in_date` .. `out_date`"},
        "zh": {
            "name": "申万行业归属 2014 版",
            "seo_title": "申万 行业分类 2014版 归属 历史 数据 下载 parquet",
            "desc": "申万 2014 版行业归属，{ds_rows} 行；含一至三级行业代码与名称、纳入与移出日期，覆盖 2014 版有效期内的完整历史。",
            "intro": "`reference/sw_member_2014.parquet` 是申万 2014 版行业归属表，{ds_rows} 行，包含一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`，覆盖 2014 版有效期内每只股票的行业归属历史。2021-12-13 起请配合 2021 版使用。",
            "kw": ["申万 行业分类 2014", "股票 行业归属 历史 parquet",
                   "申万 一级 二级 三级 行业", "行业分类 回测 数据"],
        },
        "en": {
            "name": "SW industry membership, 2014 edition",
            "seo_title": "Shenwan industry classification 2014 membership history parquet",
            "desc": "Shenwan 2014 industry membership, {ds_rows} rows with level-1 to level-3 codes and names and in/out dates, the full history of the 2014 edition.",
            "intro": "`reference/sw_member_2014.parquet` is the Shenwan 2014 industry membership table: {ds_rows} rows with level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`, the full membership history while the 2014 edition was in force. From 2021-12-13 use the 2021 edition.",
            "kw": ["Shenwan industry classification 2014", "stock industry membership parquet",
                   "SW level 1 2 3 industries", "industry classification backtest"],
        },
        "update": ("历史版本（2021-12 起由 2021 版接替）", "Historical edition (succeeded by the 2021 edition from 2021-12)"),
        "notes": {
            "zh": [
                "2014 版与 2021 版是两套分类，按日期选用其中一版。",
                "`out_date` 右端包含；为空表示仍属该行业。",
            ],
            "en": [
                "The 2014 and 2021 editions are separate taxonomies; pick one by date.",
                "`out_date` is inclusive; null means still in that industry.",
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
        "range_note": {"zh": "按 `in_date` .. `out_date` 统计；部分老股的 `in_date` 沿用原始行业表的早期日期（最早 1986-12-20）", "en": "By `in_date` .. `out_date`; some older stocks keep the early `in_date` from the source industry table (earliest 1986-12-20)"},
        "zh": {
            "name": "申万行业归属 2021 版",
            "seo_title": "申万 行业分类 2021版 归属 历史 数据 下载 parquet",
            "desc": "申万 2021 版行业归属，{ds_rows} 行；含一至三级行业代码与名称、纳入与移出日期，2021-12-13 起生效。",
            "intro": "`reference/sw_member_2021.parquet` 是申万 2021 版行业归属表，{ds_rows} 行，列结构与 2014 版一致：一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`。2021 版自 2021-12-13 起生效，新设或拆分的行业以更晚的 `in_date` 出现。",
            "kw": ["申万 行业分类 2021", "申万 行业 归属 下载",
                   "股票 行业 分类 parquet", "申万 2021 行业 回测"],
        },
        "en": {
            "name": "SW industry membership, 2021 edition",
            "seo_title": "Shenwan industry classification 2021 membership history parquet",
            "desc": "Shenwan 2021 industry membership, {ds_rows} rows with level-1 to level-3 codes and names and in/out dates, in force from 2021-12-13.",
            "intro": "`reference/sw_member_2021.parquet` is the Shenwan 2021 industry membership table: {ds_rows} rows with the same columns as the 2014 edition, namely level-1 to level-3 codes and names, `in_date` / `out_date` and `sw_version`. The 2021 edition is in force from 2021-12-13, and new or split industries appear with a later `in_date`.",
            "kw": ["Shenwan industry classification 2021", "SW industry membership download",
                   "stock industry parquet", "industry taxonomy 2021"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "2021 版自 2021-12-13 起生效，之前请用 2014 版。",
                "`out_date` 右端包含；为空表示仍属该行业。",
                "部分老股的 `in_date` 沿用原始行业表的早期日期（最早 1986-12-20）。",
            ],
            "en": [
                "The 2021 edition is in force from 2021-12-13; use the 2014 edition before that.",
                "`out_date` is inclusive; null means still in that industry.",
                "Some older stocks keep the early `in_date` from the source industry table (earliest 1986-12-20).",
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
        "range_hint": ("2018-01-02", "2026-12-11"),
        "zh": {
            "name": "筹码分布（{ds_y0}–{ds_y1}）",
            "seo_title": "A股 筹码分布 数据 下载 parquet 成本分布 获利比例",
            "desc": "A 股每日筹码分布，{ds_start} 至 {ds_end}，{ds_rows} 行；含成本分位、加权平均成本、历史高低位与获利比例。",
            "intro": "`reference/chip_distribution_daily/` 按年保存每只股票每个交易日的筹码分布：历史成本区间、5 / 15 / 50 / 85 / 95 分位成本、加权平均成本和获利比例，持仓成本、套牢盘、获利盘相关研究直接可用。",
            "kw": ["A股 筹码分布 下载", "筹码 成本 分位 parquet", "获利比例 数据",
                   "股票 持仓成本 分布"],
        },
        "en": {
            "name": "Chip distribution ({ds_y0}–{ds_y1})",
            "seo_title": "China A-share chip distribution data download parquet cost percentiles",
            "desc": "Daily chip distribution for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows with cost percentiles, weighted average cost and winner rate.",
            "intro": "`reference/chip_distribution_daily/` stores the daily chip distribution for every stock by year: historical cost range, the 5/15/50/85/95 cost percentiles, weighted average cost and winner rate, ready for research on holding cost, trapped and profitable positions.",
            "kw": ["China A-share chip distribution", "cost percentile parquet",
                   "winner rate data", "holding cost distribution"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`winner_rate` 为百分数；成本价与加权平均成本单位为元。",
                "一行对应一只股票一个交易日；与全市场对齐时用 join。",
            ],
            "en": [
                "`winner_rate` is a percentage; costs are in CNY.",
                "One row per stock-day; join when aligning to the full market.",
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
        "range_hint": ("2010-01-04", "2034-01-20"),
        "zh": {
            "name": "限售解禁（{ds_y0}–{ds_y1}）",
            "seo_title": "A股 限售解禁 数据 下载 parquet 解禁 股东 明细",
            "desc": "A 股限售解禁明细，{ds_start} 至 {ds_end}，{ds_rows} 行；按解禁日分年，一行一条持有人明细，含公告日、解禁数量与比例，并含已公告的未来解禁计划。",
            "intro": "`reference/share_unlock_schedule/` 按解禁年份保存限售解禁明细，一行是一条持有人记录：公告日、解禁日、解禁股数、解禁比例、股份类型和持有人名称。已公告的未来解禁计划一并收录，提前看到每只股票的解禁时间表。",
            "kw": ["A股 限售解禁 下载", "解禁 时间表 parquet", "限售股 解禁 比例",
                   "解禁 股东 明细 数据"],
        },
        "en": {
            "name": "Share unlock schedule ({ds_y0}–{ds_y1})",
            "seo_title": "China A-share restricted share unlock schedule download parquet",
            "desc": "Restricted-share unlock details for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows by unlock year, one row per holder with announcement date, shares and ratio, announced future unlocks included.",
            "intro": "`reference/share_unlock_schedule/` stores unlock details by unlock year, one row per holder: announcement date, unlock date, shares and ratio, share type and holder name. Announced future unlocks are included, so each stock's unlock calendar is visible in advance.",
            "kw": ["China A-share share unlock schedule", "restricted shares parquet",
                   "unlock ratio by holder", "lockup expiry data"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "同一解禁事件的数量与比例出现在每条持有人记录上；事件口径按 `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` 去重。",
                "按公告时点取数用 `ann_date <= t`。",
                "`unlock_ratio` 为百分数，`unlock_shares` 单位为股。",
            ],
            "en": [
                "An event's shares and ratio repeat on every holder row; deduplicate by `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` for event-level use.",
                "Point-in-time: filter with `ann_date <= t`.",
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
# announced unlocks from 2027 onward, whole market
upcoming = (unlock.filter(pl.col("unlock_date") >= pl.date(2027, 1, 1))
                  .sort("unlock_date")
                  .collect())
print(upcoming.head())""",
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
            "desc": "A 股股东增减持公告明细，{ds_start} 至 {ds_end}，{ds_rows} 行；含持有人类型、增减方向、变动股数、比例与均价。",
            "intro": "`reference/shareholder_trades.parquet` 收录 {ds_rows} 条股东增减持公告明细：持有人名称与类型、增持或减持方向、变动股数与比例、变动后持股与比例、均价和总股本，研究大股东与高管动向一表即得。",
            "kw": ["A股 股东增持 减持 数据", "高管 增减持 parquet",
                   "股东 变动 比例 历史", "增持 减持 公告 明细"],
        },
        "en": {
            "name": "Shareholder increases and decreases",
            "seo_title": "China A-share shareholder increase decrease data download parquet",
            "desc": "Shareholder increase/decrease filings for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows with holder type, direction, shares, ratios and average price.",
            "intro": "`reference/shareholder_trades.parquet` contains {ds_rows} shareholder increase/decrease filing details: holder name and type, direction, shares and ratio changed, post-trade holding and ratio, average price and total shares, everything needed to follow major holders and insiders.",
            "kw": ["China A-share shareholder trades", "insider buying selling parquet",
                   "shareholder ratio changes", "increase decrease filings"],
        },
        "update": ("批量更新", "Updated in batches"),
        "notes": {
            "zh": [
                "`change_ratio` / `after_ratio` 为百分数；股数单位为股。",
                "一行是一条公告明细；按公告时点取数用 `ann_date <= t`。",
            ],
            "en": [
                "`change_ratio` / `after_ratio` are percentages; shares are in shares.",
                "One row per filing detail; point-in-time filter with `ann_date <= t`.",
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
