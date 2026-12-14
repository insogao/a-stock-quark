"""Market-data page metadata (quotes + indices). Counts come from the manifest."""

from __future__ import annotations

from model import S

MARKET_DATASETS = [
    {
        "id": "stock-1m",
        "kind": "quote",
        "prefix": "stock/1m/",
        "path": "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet",
        "coverage": "years",
        "year_label": "1m 分片",
        "zh": {
            "name": "A 股 1 分钟 K 线（2011–2026）",
            "seo_title": "A股 1分钟K线 历史数据 下载 2011-2026 parquet | a-stock-quark",
            "desc": "A 股全市场（含退市）1 分钟 K 线历史数据，2011-01-04 至 2026-12-10，35.09 亿行，按月分片 Parquet，每片小于 48 MB，免费下载，每个交易日更新。",
            "intro": "`stock/1m/` 按月分片保存全市场 1 分钟 K 线，覆盖 2011-01-04 至 2026-12-10，共 1,157 个 Parquet 文件、3,509,183,692 行。每行是一根 1 分钟 bar：`ts` 为 bar 结束时刻，`symbol` 为 6 位代码加交易所后缀，价格为不复权原始价。分片按年月组织，单文件始终小于 48 MB，便于自动同步和按需扫描。",
            "kw": ["A股 1分钟K线", "1分钟K线 历史数据 下载", "A股 分钟数据 parquet",
                   "2011-2026 分钟行情", "全市场 1m 数据"],
        },
        "en": {
            "name": "A-share 1-minute bars (2011–2026)",
            "seo_title": "A-share 1-minute K-line historical data download 2011-2026 parquet",
            "desc": "Free A-share 1-minute K-line history, 2011-01-04 to 2026-12-10: 3.51 billion rows in monthly Parquet parts under 48 MB each, updated every trading day.",
            "intro": "`stock/1m/` holds the full-market 1-minute K-line history from 2011-01-04 to 2026-12-10: 1,157 Parquet files and 3,509,183,692 rows. Each row is one 1-minute bar. `ts` is the bar END time, `symbol` is a 6-digit code plus exchange suffix, and prices are raw (unadjusted). Parts are organised by year and month, and every file stays under 48 MB, which keeps automated sync and selective scans simple.",
            "kw": ["A-share 1-minute bars", "China A-share minute data download",
                   "1-minute K-line parquet", "2011-2026 intraday data", "full market 1m bars"],
        },
        "update": {
            "zh": "每个交易日收盘后（约 17:00）追加当日分钟线；当月最后一片为 `open`，月末收口为 `sealed` 后永不修改。",
            "en": "New bars are appended after each trading close (around 17:00 CST). The current month's last part is `open`; at month end it becomes `sealed` and is never modified again.",
        },
        "caveats": {
            "zh": [
                "`ts` 是 bar 结束时刻：`09:30` 是开盘集合竞价 bar，`09:31` bar 覆盖 09:30:00–09:30:59，全天共 241 根。",
                "2011 至 2026-09 的全天停牌股票会填充 241 根零成交平盘 bar；2026-10 起不再伪造，停牌见 `reference/suspensions.parquet`，缺口分类见 `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`。",
                "`volume` 已由手换算为股（×100），`amount` 已由千元换算为元（×1000），北交所同样处理。",
                "数据由撮合成交快照聚合，不含逐笔成交明细，不适合订单流或微观结构研究。",
                "未映射到交易所的新三板老代码记 `.NQ`，不在股票池内。",
            ],
            "en": [
                "`ts` is the bar END time: `09:30` is the opening call-auction bar, the `09:31` bar covers 09:30:00–09:30:59, and there are 241 bars per day.",
                "From 2011 to 2026-09, stocks suspended all day are filled with 241 zero-volume flat bars. From 2026-10 that fill stops; suspensions are listed in `reference/suspensions.parquet` and gaps are classified in `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`.",
                "`volume` is already converted from lots to shares (x100) and `amount` from thousand yuan to yuan (x1000), including the Beijing exchange.",
                "Bars are aggregated from matching snapshots, not tick-by-tick trades, so they are not suitable for order-flow or microstructure research.",
                "Unmapped legacy NEEQ codes carry `.NQ` and are outside the stock universe.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "bar 结束时刻的 Unix 毫秒（UTC 时间轴，北京时间 = UTC+8）",
              "milliseconds", "Bar END time in Unix milliseconds (UTC axis; Beijing = UTC+8)"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG` / `.XSHE` / `.XBSE`",
              "—", "6-digit code + `.XSHG` / `.XSHE` / `.XBSE`"),
            S("open", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("high", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("low", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("close", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("volume", "double", "股", "原始手数 ×100 已换算", "shares", "Converted from lots (x100)"),
            S("amount", "double", "元", "原始千元 ×1000 已换算", "CNY", "Converted from thousand yuan (x1000)"),
        ],
        "example": """import polars as pl

lf = pl.scan_parquet("stock/1m/**/*.parquet")
bars = (lf.filter(pl.col("symbol") == "600000.XSHG")
          .head(10)
          .collect())
print(bars)""",
    },
    {
        "id": "stock-1d",
        "kind": "quote",
        "prefix": "stock/1d/",
        "path": "stock/1d/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "日线文件",
        "range_hint": ("2011-01-04", "2026-12-10"),
        "zh": {
            "name": "A 股日线（2011–2026）",
            "seo_title": "A股 日线 历史数据 下载 2011-2026 parquet 全市场含退市",
            "desc": "A 股全市场日线历史数据，2011-01-04 至 2026-12-10，14,371,980 行，一年一个 Parquet 文件，与 1 分钟线共用同一套 8 列 Schema。",
            "intro": "`stock/1d/` 按年份保存全市场日线：2011–2026 共 16 个文件、14,371,980 行，覆盖 2011-01-04 至 2026-12-10。日线与 1 分钟线共用同一套 8 列 Arrow Schema，Polars 或 DuckDB 可以直接用 `**/*.parquet` 一次扫描，不需要拼接不同格式。",
            "kw": ["A股 日线 数据 下载", "股票日线 parquet", "2011-2026 日行情",
                   "全市场 日线 含退市", "A股 历史行情 数据"],
        },
        "en": {
            "name": "A-share daily bars (2011–2026)",
            "seo_title": "A-share daily bar historical data download 2011-2026 parquet",
            "desc": "Free A-share daily bar history, 2011-01-04 to 2026-12-10: 14,371,980 rows, one Parquet file per year, sharing the same 8-column schema as the 1-minute bars.",
            "intro": "`stock/1d/` stores full-market daily bars by year: 16 files and 14,371,980 rows from 2011-01-04 to 2026-12-10. Daily and 1-minute bars share the same 8-column Arrow schema, so Polars or DuckDB can scan `**/*.parquet` in one pass with no format stitching.",
            "kw": ["A-share daily bars", "China stock daily data parquet",
                   "2011-2026 daily OHLCV", "full market daily bars including delisted"],
        },
        "update": {
            "zh": "每个交易日收盘后追加当日日线；当年文件为 `open`，跨年后 `sealed`。",
            "en": "One row per symbol is appended after each trading close. The current year's file is `open`; it becomes `sealed` after the year ends.",
        },
        "caveats": {
            "zh": [
                "日线 `ts` 是当日 00:00（UTC）的毫秒值，用 `pl.from_epoch(\"ts\", time_unit=\"ms\").dt.date()` 转成日期。",
                "与 1 分钟线一样，价格为不复权原始价；复权请用 `stock/adj_factor/` 的累计因子。",
                "`volume` 为股、`amount` 为元，均已从原始单位换算。",
                "涨跌停价不要从日线价格反推，请用 `reference/price_limits/` 与 `limit_basis`。",
            ],
            "en": [
                "Daily `ts` is 00:00 UTC of that date in milliseconds; convert with `pl.from_epoch(\"ts\", time_unit=\"ms\").dt.date()`.",
                "As with 1-minute bars, prices are raw and unadjusted; apply the cumulative factors from `stock/adj_factor/`.",
                "`volume` is in shares and `amount` in CNY, already converted from source units.",
                "Do not infer price limits from daily prices; use `reference/price_limits/` and its `limit_basis` column.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "当日 00:00（UTC）的 Unix 毫秒",
              "milliseconds", "00:00 UTC of the trading date, in Unix milliseconds"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG` / `.XSHE` / `.XBSE`",
              "—", "6-digit code + `.XSHG` / `.XSHE` / `.XBSE`"),
            S("open", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("high", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("low", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("close", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("volume", "double", "股", "原始手数 ×100 已换算", "shares", "Converted from lots (x100)"),
            S("amount", "double", "元", "原始千元 ×1000 已换算", "CNY", "Converted from thousand yuan (x1000)"),
        ],
        "example": """import polars as pl

px = pl.read_parquet("stock/1d/2024.parquet")
one = (px.filter(pl.col("symbol") == "000001.XSHE")
         .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
         .select(["date", "open", "high", "low", "close", "volume"]))
print(one.head())""",
    },
    {
        "id": "adj-factor",
        "kind": "quote",
        "prefix": "stock/adj_factor/",
        "path": "stock/adj_factor/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "因子文件",
        "range_hint": ("1900-01-01", "2026-12-11"),
        "range_note": {
            "zh": "含 2011 年前的 carry-in 占位行（`1900-01-01`）",
            "en": "includes pre-2011 carry-in placeholder rows (`1900-01-01`)",
        },
        "zh": {
            "name": "复权因子（事件表）",
            "seo_title": "A股 复权因子 数据 下载 前复权 后复权 parquet 2011-2026",
            "desc": "A 股复权因子变更事件表，1900-01-01 至 2026-12-11，58,474 行，一年一份 Parquet；累计因子，按 (symbol, date) 向后 asof 取最近一次变更。",
            "intro": "`stock/adj_factor/` 是复权因子的变更事件表，不是日频表：只在某只股票发生除权除息的交易日新增一行。2011–2026 共 16 个文件、58,474 行。用法是按 `(symbol, date)` 向后 asof 对齐到日频面板，再计算后复权或前复权价格；没有新行的日期沿用最近一次变更值。",
            "kw": ["A股 复权因子 下载", "前复权 后复权 计算", "除权除息 数据 parquet",
                   "复权因子 asof", "A股 复权 历史数据"],
        },
        "en": {
            "name": "Adjustment factors (event table)",
            "seo_title": "A-share adjustment factor data download, forward/backward adjusted prices",
            "desc": "A-share adjustment-factor change events from 1900-01-01 to 2026-12-11: 58,474 rows, one Parquet file per year, aligned by backward asof on (symbol, date).",
            "intro": "`stock/adj_factor/` is a change-event table, not a daily table: a row exists only when a stock's adjustment factor changes on an ex-rights or ex-dividend day. The 2011–2026 set has 16 files and 58,474 rows. Align it to a daily panel with a backward asof join on `(symbol, date)`, then compute backward- or forward-adjusted prices; dates without a new row carry the last change forward.",
            "kw": ["A-share adjustment factor", "forward adjusted price", "backward adjusted price",
                   "ex-dividend data parquet", "asof adjustment factors"],
        },
        "update": {
            "zh": "仅在某交易日确有除权除息时，向当年文件追加一行；当年文件为 `open`。",
            "en": "A row is appended only when a stock actually goes ex-rights or ex-dividend. The current year's file is `open`.",
        },
        "caveats": {
            "zh": [
                "这是事件表：不要按交易日直接 join，也不要线性插值；必须按 `(symbol, date)` 向后 asof 前向填充。",
                "后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。两种复权都只用比值。",
                "复权只作用于价格；成交量、成交额、换手率等不乘因子。",
                "`symbol` 后缀是 `.SH` / `.SZ` / `.BJ` / `.NQ`（如 `600000.SH`），与 1m / 1d 的 `.XSHG` / `.XSHE` / `.XBSE` 不同，这是全库唯一后缀不一致的股票类表；对齐前先映射（`.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，`.NQ` 无 v2 对应直接丢弃），或用 6 位代码做键。",
                "`stock/adj_factor/2011.parquet` 额外带每只股票 2010-12-31 之前的最后一行作为 carry-in，多数是 `1900-01-01` 的 1.0 占位行。",
                "从未除权的股票没有因子行，按 1.0 处理；因子变更日即除权除息日，当日价格已是除权后价格。",
            ],
            "en": [
                "This is an event table: never join it by date directly or interpolate. Use a backward asof join on `(symbol, date)` and carry the last value forward.",
                "Backward-adjusted price = raw price x `adj_factor`; forward-adjusted price = raw price x f(t) / f(anchor date). Both are ratios only.",
                "Adjustment applies to prices only; volume, amount and turnover ratios are not multiplied.",
                "`symbol` uses `.SH` / `.SZ` / `.BJ` / `.NQ` (e.g. `600000.SH`), not the `.XSHG` / `.XSHE` / `.XBSE` of the 1m / 1d bars: this is the only stock table with a different suffix. Map it first (`.SH->.XSHG`, `.SZ->.XSHE`, `.BJ->.XBSE`, drop `.NQ`, which has no v2 counterpart) or join on the 6-digit code.",
                "`stock/adj_factor/2011.parquet` carries each stock's last pre-2011 row as carry-in, mostly a 1.0 placeholder dated `1900-01-01`.",
                "A stock that never adjusted has no factor row and should be treated as 1.0. The change date is the ex-date, and that day's price is already post-adjustment.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + `.SH` / `.SZ` / `.BJ` / `.NQ`（与行情表不同）",
              "—", "6-digit code + `.SH` / `.SZ` / `.BJ` / `.NQ` (unlike the bar tables)"),
            S("date", "date32", "日期", "因子变更日（除权除息日）", "date", "Factor change date (ex-date)"),
            S("adj_factor", "double", "倍数", "累计因子，上市首日 = 1.0", "ratio", "Cumulative factor, 1.0 on listing day"),
        ],
        "example": """import polars as pl

# Bars use .XSHG/.XSHE/.XBSE, factors use .SH/.SZ/.BJ/.NQ: map suffixes or join on the 6-digit code.
SUFFIX = dict(SH="XSHG", SZ="XSHE", BJ="XBSE")
def to_v2_symbol(symbol: str):
    code, suf = symbol.rsplit(".", 1)
    return code + "." + SUFFIX[suf] if suf in SUFFIX else None  # .NQ dropped
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"),
                      pl.col("symbol").str.slice(0, 6).alias("code"))
        .sort(["code", "date"]))
fac = (pl.read_parquet("stock/adj_factor/2024.parquet")
         .with_columns(pl.col("symbol").str.slice(0, 6).alias("code"))
         .sort(["code", "date"]))

px = (px.join_asof(fac, on="date", by="code", strategy="backward")
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.select(["symbol", "date", "close", "close_hfq"]).tail())""",
    },
    {
        "id": "index-1d",
        "kind": "index",
        "prefix": "index/1d/",
        "path": "index/1d/<code>.parquet",
        "coverage": "index",
        "year_label": "指数文件",
        "range_hint": ("2005-01-04", "2026-12-11"),
        "zh": {
            "name": "宽基指数日线（9 个指数）",
            "seo_title": "A股 指数 日线 历史数据 下载 上证指数 沪深300 中证1000 parquet",
            "desc": "9 个 A 股宽基指数日线，2005-01-04 至 2026-12-11，39,356 行；文件名为 .SH/.SZ/.CSI 后缀，列为 date + OHLC + volume + amount。",
            "intro": "`index/1d/` 提供 9 个宽基指数的日线，共 39,356 行：上证指数、沪深 300、科创 50、中证 1000、中证 500、深证成指、创业板指、国证 2000 与中证 2000。每个指数一个文件，文件名为指数代码加 `.SH` / `.SZ` / `.CSI` 后缀（与 `.XSHG` / `.XSHE` / `.XBSE` 的 1m/1d 行情和参考表不同，也与沿用 `.SH`/`.SZ`/`.BJ` 的 `stock/adj_factor` 不同，指数这里是第三种写法）。",
            "kw": ["上证指数 历史数据 下载", "沪深300 日线 parquet", "中证1000 指数数据",
                   "A股 宽基指数 日线", "指数 历史行情 数据"],
        },
        "en": {
            "name": "Broad-market index daily bars (9 indices)",
            "seo_title": "China A-share index daily bars download: SSE, CSI 300, CSI 1000 parquet",
            "desc": "Daily bars for 9 China A-share broad indices, 2005-01-04 to 2026-12-11, 39,356 rows; file names use .SH/.SZ/.CSI and columns are date + OHLC + volume + amount.",
            "intro": "`index/1d/` provides daily bars for 9 broad indices, 39,356 rows in total: SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000 and CSI 2000. Each index is one file named with its code plus a `.SH` / `.SZ` / `.CSI` suffix (different from the `.XSHG` / `.XSHE` / `.XBSE` of the 1m/1d bars and reference tables, and from the `.SH`/`.SZ`/`.BJ` of `stock/adj_factor`; indices use a third form).",
            "kw": ["SSE Composite history download", "CSI 300 daily parquet",
                   "CSI 1000 index data", "China A-share index daily bars"],
        },
        "update": {
            "zh": "随发布更新，文件状态为 `sealed`。",
            "en": "Updated with releases; files are `sealed`.",
        },
        "caveats": {
            "zh": [
                "指数为点位口径：`open/high/low/close` 是指数点，不是元。",
                "深市指数的 `volume` / `amount` 是成分股口径，不等于全市场总量；不要用它统计全市场成交。",
                "文件名后缀是 `.SH` / `.SZ` / `.CSI`，与 1m/1d 行情和参考表的 `.XSHG` / `.XSHE` / `.XBSE` 不同，也与 `stock/adj_factor` 的 `.SH` / `.SZ` / `.BJ` 不同。",
                "各指数起始日期不同，短历史指数的行数明显更少。",
            ],
            "en": [
                "These are index levels: `open/high/low/close` are index points, not CNY prices.",
                "For Shenzhen indices, `volume` / `amount` cover constituents only and are not whole-market totals.",
                "File suffixes are `.SH` / `.SZ` / `.CSI`, unlike the `.XSHG` / `.XSHE` / `.XBSE` of the 1m/1d bars and reference tables, and unlike the `.SH` / `.SZ` / `.BJ` of `stock/adj_factor`.",
                "Start dates differ by index, so shorter-history indices have materially fewer rows.",
            ],
        },
        "schema": [
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("open", "double", "指数点", "开盘点位", "index points", "Opening level"),
            S("high", "double", "指数点", "最高点位", "index points", "High level"),
            S("low", "double", "指数点", "最低点位", "index points", "Low level"),
            S("close", "double", "指数点", "收盘点位", "index points", "Closing level"),
            S("volume", "double", "股", "成交量（股）", "shares", "Volume in shares"),
            S("amount", "double", "元", "成交额（元）", "CNY", "Turnover in CNY"),
        ],
        "example": """import polars as pl

idx = pl.read_parquet("index/1d/000300.SH.parquet")
print(idx.tail(5))""",
    },
    {
        "id": "index-1m",
        "kind": "index",
        "prefix": "index/1m/",
        "path": "index/1m/<code>/<YYYY>.parquet",
        "coverage": "years",
        "year_label": "指数分钟年文件",
        "range_hint": ("2011-01-04", "2026-11-30"),
        "zh": {
            "name": "宽基指数分钟线（6 个指数）",
            "seo_title": "A股 指数 1分钟K线 历史数据 下载 上证指数 沪深300 parquet",
            "desc": "6 个 A 股宽基指数 1 分钟 K 线，2011-01-04 至 2026-11-30，每个指数按年份分文件；列为 ts + symbol + OHLC + volume + amount，与个股分钟线同一套 8 列。",
            "intro": "`index/1m/` 保存 6 个宽基指数的 1 分钟 K 线：上证指数、沪深 300、科创 50、中证 1000、深证成指与创业板指。每个指数一个目录，一年一个 Parquet 文件（`index/1m/<code>/<YYYY>.parquet`），共 82 个文件。列与个股 1 分钟线完全一致，`symbol` 用 `.SH` / `.SZ` 后缀而不是 `.XSHG` / `.XSHE`，因此可以把指数分钟线与个股分钟线放进同一套读取代码。",
            "kw": ["上证指数 分钟线 下载", "沪深300 1分钟K线 parquet", "指数 分钟数据 历史",
                   "A股 指数 日内行情", "科创50 1分钟数据"],
        },
        "en": {
            "name": "Broad-market index 1-minute bars (6 indices)",
            "seo_title": "China A-share index 1-minute bars download: SSE, CSI 300 parquet",
            "desc": "1-minute bars for 6 China A-share broad indices, 2011-01-04 to 2026-11-30, one file per index per year; ts + symbol + OHLC + volume + amount, the same 8 columns as the stock minute bars.",
            "intro": "`index/1m/` holds 1-minute bars for 6 broad indices: SSE Composite, CSI 300, STAR 50, CSI 1000, SZSE Component and ChiNext. Each index is one directory with one Parquet file per year (`index/1m/<code>/<YYYY>.parquet`), 82 files in total. The columns match the stock 1-minute bars exactly; `symbol` uses `.SH` / `.SZ` instead of `.XSHG` / `.XSHE`, so index and stock minute bars can share one loader.",
            "kw": ["SSE Composite minute bars", "CSI 300 1-minute parquet",
                   "China index intraday data", "index minute bars download"],
        },
        "update": {
            "zh": "随发布更新；当年文件为 `open`，往年文件 `sealed`。分钟史本身只从 2009 年起，各指数起始日不同。",
            "en": "Updated with releases; the current year's files are `open`, earlier years are `sealed`. Minute history itself starts in 2009, and each index has its own first day.",
        },
        "caveats": {
            "zh": [
                "`ts` 同样是 bar 结束时刻：`09:30` 是集合竞价 bar，`09:31` 覆盖 09:30:00–09:30:59，全天 241 根（没有 `13:00` 那根）。",
                "`open/high/low/close` 是指数点位，不是元；不要当作可交易价格。",
                "`000688.SH`（科创 50）的 `volume` / `amount` 与日线不同口径且倍数不固定，**量额请用 `index/1d`**，OHLC 可直接使用。",
                "只有 6 个指数有分钟线；`index/1d` 的 9 个指数里，中证 500、国证 2000 与中证 2000 没有分钟数据。",
                "`000688.SH` 从 2021-01-04、`000852.SH` 从 2015-01-05 起才有数据，不能用来向前回补更早的日线。",
            ],
            "en": [
                "`ts` is the bar END time too: `09:30` is the call-auction bar, `09:31` covers 09:30:00-09:30:59, and there are 241 bars per day (no `13:00` bar).",
                "`open/high/low/close` are index levels, not CNY prices; do not treat them as tradable prices.",
                "For `000688.SH` (STAR 50) `volume` / `amount` are on a different, non-constant scale from the daily bars: use `index/1d` for turnover, the OHLC is exact.",
                "Only 6 of the 9 indices in `index/1d` have minute bars; CSI 500, CNI 2000 and CSI 2000 do not.",
                "`000688.SH` starts 2021-01-04 and `000852.SH` starts 2015-01-05, so they cannot backfill earlier daily history.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "bar 结束时刻的 Unix 毫秒", "milliseconds",
              "Bar END time in Unix milliseconds"),
            S("symbol", "string", "—", "指数代码 + `.SH` / `.SZ`", "—",
              "Index code + `.SH` / `.SZ`"),
            S("open", "double", "指数点", "开盘点位", "index points", "Opening level"),
            S("high", "double", "指数点", "最高点位", "index points", "High level"),
            S("low", "double", "指数点", "最低点位", "index points", "Low level"),
            S("close", "double", "指数点", "收盘点位", "index points", "Closing level"),
            S("volume", "double", "股", "成交量（股）；`000688.SH` 口径不可用",
              "shares", "Volume in shares; unavailable for `000688.SH`"),
            S("amount", "double", "元", "成交额（元）；`000688.SH` 口径不可用",
              "CNY", "Turnover in CNY; unavailable for `000688.SH`"),
        ],
        "example": """import polars as pl

bars = pl.read_parquet("index/1m/000300.SH/2024.parquet")
hs300 = (bars.with_columns(
            pl.from_epoch("ts", time_unit="ms").dt.convert_time_zone("Asia/Shanghai").alias("dt"))
         .select(["dt", "open", "high", "low", "close", "volume"]))
print(hs300.head())""",
    },
]
