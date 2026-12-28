"""Fundamental dataset pages. Counts and dates are `{ds_*}` tokens filled from the manifest."""

from __future__ import annotations

from model import S

_UPD = ("每个交易日更新", "Updated every trading day")
_PIT_ZH = [
    "回测按 `available_date <= t` 取数；它是公告后的下一个交易日。源数据只有公告日期，没有几点几分。",
    "文件按 `available_date` 的年份存放，读取时把所有年份一起读。",
]
_PIT_EN = [
    "Filter with `available_date <= t` in backtests; it is the next trading day after publication. Only the publication day is known, not the time.",
    "Files are split by the year of `available_date`; read all years together.",
]
_KEY = [
    S("symbol", "string", "—", "6 位代码 + 交易所后缀", "—", "6-digit code + exchange suffix"),
    S("report_period", "date32", "日期", "报告期", "date", "Fiscal period end"),
    S("announcement_date", "date32", "日期", "公告日", "date", "Announcement date"),
    S("available_date", "date32", "日期", "回测可用日：公告后的下一个交易日", "date", "First usable day: next trading day after publication"),
    S("version_seq", "int32", "—", "第几版，0 为首个版本", "—", "Version number, 0 = first"),
    S("is_restatement", "bool", "—", "是否为修订版", "—", "Whether the row is a revision"),
]


def _ds(id_, folder, zh, en, notes_zh, notes_en, schema, example):
    return {
        "id": id_, "kind": "fundamental", "prefix": f"fundamental/{folder}/",
        "path": f"fundamental/{folder}/<YYYY>.parquet", "coverage": "years", "update": _UPD,
        "zh": dict(zip(("name", "seo_title", "desc", "intro", "kw"), zh)),
        "en": dict(zip(("name", "seo_title", "desc", "intro", "kw"), en)),
        "notes": {"zh": notes_zh, "en": notes_en}, "schema": schema, "example": example,
    }


FUNDAMENTAL_DATASETS = [
    _ds("financials", "financials_pit",
        ("财务报表与指标（按可用日）", "A 股财报历史数据免费下载（按公告日对齐，含修订版，Parquet）",
         "A 股营收、利润、资产负债、现金流、ROE、ROIC 等，{ds_rows} 行，保留历次修订，每行标明回测可用日。",
         "`fundamental/financials_pit/` 收录三大报表核心科目、常用指标、同比、单季值和滚动四季值，共 {ds_rows} 行。每一行都写明公告日和回测可用日，修订过的财报每一版单独保留，回测只会用到当时已经公布的数字。",
         ["A股 财务数据 下载", "PIT 财务数据", "ROE ROIC 历史数据", "A股 财报 parquet"]),
        ("Financial statements and ratios (point-in-time)", "Free point-in-time China A-share financial statements (Parquet)",
         "China A-share revenue, profit, balance sheet, cash flow, ROE and ROIC: {ds_rows} rows, revisions kept, each with its first usable day.",
         "`fundamental/financials_pit/` holds core statement items, common ratios, YoY growth, single-quarter and trailing-twelve-month values: {ds_rows} rows. Every row carries its announcement date and first usable day, and each revision is kept as its own row.",
         ["China A-share point-in-time fundamentals", "A-share financial statements download", "ROE ROIC history parquet"]),
        _PIT_ZH + ["金额单位为元；ROE、利润率、同比为百分数。",
                   "`original_overwritten = true` 表示首次公布的数字已被更正覆盖，该行是更正后的数字。"],
        _PIT_EN + ["Amounts are in CNY; ROE, margins and YoY are percentages.",
                   "`original_overwritten = true` means the first-published figures were replaced and only the corrected ones survive."],
        _KEY + [
            S("revision_date", "date32", "日期", "本版数字的实际公告日", "date", "Publication date of this version"),
            S("total_revenue / revenue", "double", "元", "营业总收入 / 营业收入", "CNY", "Total / operating revenue"),
            S("net_profit_parent", "double", "元", "归母净利润（另有 `_q` 单季、`_ttm` 滚动四季）", "CNY", "Net profit to parent (`_q` quarter, `_ttm` trailing year)"),
            S("net_profit_parent_deducted", "double", "元", "扣非归母净利润", "CNY", "Net profit excluding non-recurring items"),
            S("total_assets / total_liabilities / equity_parent", "double", "元", "总资产 / 总负债 / 归母净资产", "CNY", "Assets / liabilities / parent equity"),
            S("cashflow_operating / _investing / _financing", "double", "元", "经营 / 投资 / 筹资现金流净额", "CNY", "Operating / investing / financing cash flow"),
            S("roe / roe_deducted / roa / roic", "double", "%", "回报率", "%", "Return ratios"),
            S("gross_margin / net_margin / debt_to_assets", "double", "%", "毛利率 / 净利率 / 资产负债率", "%", "Margins and leverage"),
            S("revenue_yoy / net_profit_parent_yoy", "double", "%", "营收 / 归母净利润同比", "%", "Year-on-year growth"),
            S("is_financial", "bool", "—", "是否银行、保险、证券", "—", "Bank, insurer or broker"),
            S("original_overwritten", "bool", "—", "首发数字是否已被覆盖", "—", "First-published figures replaced"),
        ], """import polars as pl
from datetime import date

t = date(2024, 5, 6)
fin = (pl.scan_parquet("fundamental/financials_pit/*.parquet")
         .filter(pl.col("available_date") <= t)
         .sort("symbol", "report_period", "version_seq")
         .group_by("symbol", maintain_order=True).last()
         .collect())
print(fin.select("symbol", "report_period", "available_date", "roe").head())"""),
    _ds("valuation-daily", "valuation_daily",
        ("每日估值 PE / PB / PS（{ds_y0}–{ds_y1}）", "A 股历史 PE PB PS 每日估值数据免费下载（{ds_y0}–{ds_y1}，Parquet）",
         "A 股每日 PE、PB、PS、股息率与总市值，{ds_start} 至 {ds_end}，{ds_rows} 行，只用当时已公布的财报计算。",
         "`fundamental/valuation_daily/` 给出每只股票每个交易日的 PE（TTM）、PB、PS（TTM）、股息率和总市值，共 {ds_rows} 行。财报公告后的下一个交易日才计入，并写明用的是哪一期财报。",
         ["A股 历史 PE PB 下载", "每日估值 数据", "A股 市盈率 历史数据", "股息率 历史 parquet"]),
        ("Daily PE / PB / PS ({ds_y0}–{ds_y1})", "Free daily China A-share PE, PB, PS history ({ds_y0}–{ds_y1}, Parquet)",
         "Daily PE, PB, PS, dividend yield and market cap for China A-shares, {ds_start} to {ds_end}: {ds_rows} rows computed only from reports already published.",
         "`fundamental/valuation_daily/` gives PE (TTM), PB, PS (TTM), dividend yield and market cap per stock and trading day: {ds_rows} rows. A report counts from the next trading day after publication, and the fiscal period used is stated.",
         ["China A-share PE PB history", "daily valuation data parquet", "A-share dividend yield history"]),
        ["数值用当天收盘价计算，收盘后才可用。", "PE 为负表示亏损；股息率为近一年税前现金分红占市值的百分数。",
         "2027 年起每半年一个文件。"],
        ["Values use the same day's close, so they are known only after the close.",
         "A negative PE means a loss; dividend yield is trailing-year pre-tax cash dividends as a percentage of market cap.",
         "Half-year files from 2027."],
        [_KEY[0], S("date", "date32", "日期", "交易日", "date", "Trading day"),
         S("close", "double", "元", "不复权收盘价", "CNY", "Raw close"),
         S("total_mv", "double", "元", "总市值", "CNY", "Total market value"),
         S("pe_ttm / pb / ps_ttm", "double", "倍", "市盈率 / 市净率 / 市销率", "x", "PE / PB / PS"),
         S("dividend_yield_ttm", "double", "%", "近一年股息率", "%", "Trailing dividend yield"),
         S("income_report_period / balance_report_period", "date32", "日期", "所用利润表 / 资产负债表的报告期", "date", "Fiscal period of the statements used")],
        """import polars as pl

v = pl.read_parquet("fundamental/valuation_daily/2024.parquet")
print(v.filter(pl.col("symbol") == "600519.XSHG").tail(3))"""),
    _ds("earnings-forecast", "earnings_forecast",
        ("业绩预告", "A 股业绩预告历史数据免费下载（Parquet）", "A 股业绩预告，{ds_rows} 条：预告类型、利润区间、变动幅度与原因，标明回测可用日。",
         "`fundamental/earnings_forecast/` 收录 {ds_rows} 条业绩预告：预增、预减、扭亏等类型，净利润区间、变动幅度、去年同期利润和公司说明的原因，后来更正过的预告按版本编号分行保留（2013 年起较完整）。",
         ["A股 业绩预告 数据", "预增 预减 历史数据", "业绩预告 parquet"]),
        ("Earnings pre-announcements", "Free China A-share earnings pre-announcement data (Parquet)", "China A-share earnings pre-announcements: {ds_rows} rows with type, profit range and stated reason.",
         "`fundamental/earnings_forecast/` holds {ds_rows} earnings pre-announcements with type, net profit range, change range, prior-year profit and the company's stated reason; later corrections are kept as numbered versions (most complete from 2013 onward).",
         ["China A-share earnings guidance data", "profit warning history parquet"]),
        _PIT_ZH, _PIT_EN,
        _KEY + [S("first_announcement_date", "date32", "日期", "首次预告日", "date", "First announcement date"),
                S("forecast_type", "string", "—", "预增、预减、扭亏等", "—", "Type, in Chinese"),
                S("change_pct_min / change_pct_max", "double", "%", "净利润变动幅度", "%", "Profit change range"),
                S("net_profit_min_cny / net_profit_max_cny", "double", "元", "净利润区间", "CNY", "Net profit range"),
                S("last_year_net_profit_cny", "double", "元", "去年同期净利润", "CNY", "Prior-year profit"),
                S("summary / change_reason", "string", "—", "摘要 / 变动原因", "—", "Summary / reason, in Chinese")],
        """import polars as pl

f = pl.read_parquet("fundamental/earnings_forecast/*.parquet")
print(f.filter(pl.col("symbol") == "300750.XSHE").tail(3))"""),
    _ds("earnings-express", "earnings_express",
        ("业绩快报", "A 股业绩快报历史数据免费下载（Parquet）", "A 股业绩快报，{ds_rows} 条：正式财报之前公布的营收、利润、净资产，标明回测可用日。",
         "`fundamental/earnings_express/` 收录 {ds_rows} 条业绩快报，是公司在正式财报之前先公布的营收、利润、总资产和净资产。",
         ["A股 业绩快报 数据", "业绩快报 parquet"]),
        ("Preliminary earnings", "Free China A-share preliminary earnings data (Parquet)", "China A-share preliminary earnings: {ds_rows} rows published ahead of the full reports.",
         "`fundamental/earnings_express/` holds {ds_rows} preliminary earnings reports: revenue, profit, assets and equity published ahead of the full report.",
         ["China A-share preliminary earnings", "earnings flash data parquet"]),
        _PIT_ZH + ["金额单位为元。"], _PIT_EN + ["Amounts are in CNY."],
        _KEY + [S("revenue / operating_profit / total_profit / net_profit_parent", "double", "元", "营收 / 营业利润 / 利润总额 / 归母净利润", "CNY", "Revenue / operating / total / parent net profit"),
                S("total_assets / equity_parent", "double", "元", "总资产 / 归母净资产", "CNY", "Assets / parent equity"),
                S("diluted_eps / diluted_roe / bps", "double", "元、%", "每股收益 / ROE / 每股净资产", "CNY, %", "EPS / ROE / book value per share")],
        """import polars as pl

e = pl.read_parquet("fundamental/earnings_express/*.parquet")
print(e.filter(pl.col("symbol") == "600036.XSHG").tail(3))"""),
    _ds("dividends", "dividends",
        ("分红送转", "A 股历史分红送转数据免费下载（Parquet）", "A 股分红送转，{ds_rows} 条：预案、股东大会、实施各阶段，含登记日、除权日、派息日。",
         "`fundamental/dividends/` 收录 {ds_rows} 条分红送转记录，预案、股东大会通过、实施各记一行，含每股派息、送转比例、股权登记日、除权除息日和派息日。",
         ["A股 分红 历史数据", "送转 除权日 数据", "股息 数据 parquet"]),
        ("Dividends and share distributions", "Free China A-share dividend history (Parquet)", "China A-share dividends and share distributions: {ds_rows} rows by stage, with record, ex and pay dates.",
         "`fundamental/dividends/` holds {ds_rows} rows, one per stage (proposal, approval, implementation), with cash per share, share ratios, record, ex and pay dates.",
         ["China A-share dividend history", "ex-dividend dates parquet"]),
        _PIT_ZH + ["每股派息和送转比例都是每 1 股的数值。算实际分红时只取 `progress` 为 `实施` 的行。"],
        _PIT_EN + ["Per-share figures are per 1 share. Use rows with `progress` = `实施` (implemented) for actual payouts."],
        _KEY + [S("progress", "string", "—", "阶段：预案、股东大会通过、实施等", "—", "Stage, in Chinese"),
                S("cash_dividend_pre_tax / _after_tax", "double", "元/股", "税前 / 税后每股派息", "CNY/share", "Cash per share before / after tax"),
                S("share_dividend_per_share", "double", "股", "每股送转合计", "shares", "Bonus and conversion shares per share"),
                S("record_date / ex_date / pay_date", "date32", "日期", "登记日 / 除权日 / 派息日", "date", "Record / ex / pay date")],
        """import polars as pl

d = pl.read_parquet("fundamental/dividends/*.parquet")
paid = d.filter((pl.col("progress") == "实施") & (pl.col("symbol") == "600519.XSHG"))
print(paid.select("report_period", "ex_date", "cash_dividend_pre_tax").tail(3))"""),
]
