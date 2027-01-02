"""Market-data page metadata (quotes + indices).

Counts, sizes and dates are `{ds_*}` / global tokens filled from the manifest by
build_site.py. `notes` are neutral usage conventions; they feed the machine
files (catalog.json, llms-full.txt), not a warnings block on the page.
"""

from __future__ import annotations

from model import S

MARKET_DATASETS = [
    {
        "id": "stock-1m",
        "kind": "quote",
        "prefix": "stock/1m/",
        "path": "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet",
        "coverage": "years",
        "update": ("每交易日更新", "Updated every trading day"),
        "zh": {
            "name": "A 股 1 分钟 K 线（{ds_y0}–{ds_y1}）",
            "seo_title": "A 股 1 分钟 K 线历史数据免费下载（{ds_y0}–{ds_y1}，全市场含退市，Parquet）",
            "desc": "A 股全市场（含退市）1 分钟 K 线，{ds_start} 至 {ds_end}，{ds_rows} 行，每天 241 根，按月拆分的 Parquet 文件，免费下载，每个交易日更新。",
            "intro": "全市场每只 A 股（含已退市）从 {ds_y0} 年起的每一根 1 分钟 K 线，每个交易日 241 根，从 `09:30` 开盘集合竞价那根到 `15:00` 收盘那根。每个月按体积拆成几个小文件（单个都小于 48 MB），想研究哪一年、哪个月就下哪几个文件。价格是不复权原始价，配合复权因子即可得到前复权 / 后复权价；停牌日在 2026-09 及以前以零成交平盘 K 线表示，2026-10 起记录在停牌表 `reference/suspensions.parquet`。",
            "kw": ["A股 1分钟K线", "A股 1分钟 数据 免费 下载 parquet", "1分钟K线 历史数据 下载",
                   "A股 分钟线", "A股 分钟数据 parquet", "全市场 1m 数据 含退市", "量化 数据集 免费"],
        },
        "en": {
            "name": "A-share 1-minute bars ({ds_y0}–{ds_y1})",
            "seo_title": "Free A-share 1-minute bar history ({ds_y0}–{ds_y1}, full market incl. delisted, Parquet)",
            "desc": "Free China A-share 1-minute bars for the whole market including delisted names, {ds_start} to {ds_end}: {ds_rows} rows, 241 bars a day, in monthly Parquet files, updated every trading day.",
            "intro": "Every 1-minute bar of every A-share, delisted names included, since {ds_y0}: 241 bars per trading day, from the `09:30` opening call-auction bar to the `15:00` closing bar. Each month is split by size into a few small files (each under 48 MB), so you can download exactly the years and months you study. Prices are raw; combine them with the adjustment factors for forward or backward adjusted prices. Suspension days up to 2026-09 appear as zero-volume flat bars; from 2026-10 they are listed in `reference/suspensions.parquet`.",
            "kw": ["free China A-share 1-minute data download", "A-share 1-minute bars parquet",
                   "China A-share minute data download", "1-minute K-line parquet",
                   "free China intraday OHLCV", "survivorship-bias-free 1m bars"],
        },
        "notes": {
            "zh": [
                "`ts` 是 K 线结束时刻：`09:30` 为开盘集合竞价，`09:31` 覆盖 09:30:00–09:30:59，每天 241 根。要用集合竞价成交量做研究，请先看[分钟线使用提示](../quality.html)；2025 年起可直接用[开盘集合竞价表](auction-open.html)。",
                "`volume` 单位为股，`amount` 单位为元，北交所口径相同。",
                "停牌：2026-09 及以前的全天停牌以 241 根零成交平盘 K 线表示；2026-10 起见 `reference/suspensions.parquet` 与 `reference/stock_1m_gaps.parquet`。",
                "K 线由撮合成交快照聚合；逐笔明细见 Level-2 数据包。",
            ],
            "en": [
                "`ts` is the bar END time: `09:30` is the opening call auction, `09:31` covers 09:30:00–09:30:59, 241 bars per day. Before using call-auction volume in research, see the [minute-bar usage tips](../quality.html); from 2025 you can use the [opening call auction table](auction-open.html).",
                "`volume` is in shares and `amount` in CNY, the Beijing exchange included.",
                "Suspensions: up to 2026-09 a full-day suspension is 241 zero-volume flat bars; from 2026-10 see `reference/suspensions.parquet` and `reference/stock_1m_gaps.parquet`.",
                "Bars are aggregated from matching snapshots; tick detail is in the Level-2 package.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "K 线**结束**时刻的 Unix 毫秒（UTC 时间轴，北京时间 = UTC+8）；`09:30` 为开盘集合竞价，每天 241 根",
              "milliseconds", "Bar **END** time in Unix milliseconds (UTC axis; Beijing = UTC+8); `09:30` is the call auction, 241 bars per day"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG`（上交所）/ `.XSHE`（深交所）/ `.XBSE`（北交所）",
              "—", "6-digit code + `.XSHG` (Shanghai) / `.XSHE` (Shenzhen) / `.XBSE` (Beijing)"),
            S("open", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("high", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("low", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("close", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("volume", "double", "股", "成交量（股）", "shares", "Volume in shares"),
            S("amount", "double", "元", "成交额（元）", "CNY", "Turnover in CNY"),
        ],
        "example": """import polars as pl

# one month of minute bars; each month is split into a few part files
bars = pl.read_parquet("stock/1m/2024/2024-03.part-00.parquet")
one = (bars.filter(pl.col("symbol") == "600000.XSHG")
           .with_columns(pl.from_epoch("ts", time_unit="ms")
                           .dt.replace_time_zone("UTC")
                           .dt.convert_time_zone("Asia/Shanghai")
                           .alias("bar_end")))   # ts = bar END time
print(one.head(5))""",
    },
    {
        "id": "stock-1d",
        "kind": "quote",
        "prefix": "stock/1d/",
        "path": "stock/1d/<YYYY>.parquet",
        "coverage": "years",
        "update": ("每交易日更新", "Updated every trading day"),
        "zh": {
            "name": "A 股日线（{ds_y0}–{ds_y1}）",
            "seo_title": "A 股日线历史数据免费下载（{ds_y0}–{ds_y1}，全市场含退市，Parquet）",
            "desc": "A 股全市场（含退市）日线，{ds_start} 至 {ds_end}，{ds_rows} 行，一年一个 Parquet 文件，与 1 分钟线同一套 8 列，免费下载，每个交易日更新。",
            "intro": "全市场每只 A 股（含已退市）从 {ds_y0} 年起的日线，一年一个文件，单个文件二十来 MB，下载一个就能开始用。日线和 1 分钟线的表格列完全一致（共 8 列），同一段代码可以直接读取；价格为不复权原始价，配合复权因子即可复权。",
            "kw": ["A股 日线 数据 下载", "A股 历史数据 下载 parquet", "股票日线 免费 无需注册",
                   "全市场 日线 含退市", "A股 量化 回测 日线"],
        },
        "en": {
            "name": "A-share daily bars ({ds_y0}–{ds_y1})",
            "seo_title": "Free A-share daily bar history ({ds_y0}–{ds_y1}, full market incl. delisted, Parquet)",
            "desc": "Free China A-share daily bars for the whole market including delisted names, {ds_start} to {ds_end}: {ds_rows} rows, one Parquet file per year, the same 8 columns as the 1-minute bars, updated every trading day.",
            "intro": "Daily bars for every A-share, delisted names included, since {ds_y0}: one file per year, each around twenty megabytes, so one download is enough to start. Daily and 1-minute bars share the same 8 columns, so one loader reads both; prices are raw and the adjustment factors turn them into adjusted prices.",
            "kw": ["free China A-share daily data download", "A-share daily bars parquet",
                   "China stock daily OHLCV", "survivorship-bias-free China stocks",
                   "full market daily bars including delisted"],
        },
        "notes": {
            "zh": [
                "日线 `ts` 是当日 00:00（UTC）的毫秒值，用 `pl.from_epoch(\"ts\", time_unit=\"ms\").dt.date()` 转成日期。",
                "价格为不复权原始价；复权用 `stock/adj_factor/` 的累计因子。",
                "`volume` 为股、`amount` 为元。",
                "涨跌停价见 `reference/price_limits/`。",
            ],
            "en": [
                "Daily `ts` is 00:00 UTC of that date in milliseconds; convert with `pl.from_epoch(\"ts\", time_unit=\"ms\").dt.date()`.",
                "Prices are raw; apply the cumulative factors from `stock/adj_factor/`.",
                "`volume` is in shares and `amount` in CNY.",
                "Price limits are in `reference/price_limits/`.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "当日 00:00（UTC）的 Unix 毫秒，`.dt.date()` 即交易日",
              "milliseconds", "00:00 UTC of the trading date in Unix milliseconds; `.dt.date()` gives the date"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG` / `.XSHE` / `.XBSE`",
              "—", "6-digit code + `.XSHG` / `.XSHE` / `.XBSE`"),
            S("open", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("high", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("low", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("close", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("volume", "double", "股", "成交量（股）", "shares", "Volume in shares"),
            S("amount", "double", "元", "成交额（元）", "CNY", "Turnover in CNY"),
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
        "update": ("每交易日更新（有除权除息时新增记录）", "Updated every trading day (new rows on ex-dates)"),
        "range_note": {
            "zh": "起始日期 1900-01-01 是初始结转行：2011 年文件为每只股票带上 2011 年之前的最后一次因子（多为 1.0），保证从 2011 年第一天起就能查到复权因子。",
            "en": "The 1900-01-01 start comes from opening rows: the 2011 file carries each stock's last pre-2011 factor (mostly 1.0), so a factor is available from the first day of 2011.",
        },
        "zh": {
            "name": "复权因子（除权除息事件）",
            "seo_title": "A 股复权因子数据免费下载：前复权、后复权计算（Parquet）",
            "desc": "A 股复权因子，{ds_rows} 条除权除息记录，一年一个 Parquet 文件；读取全部年份后按股票向前匹配最近一次除权记录，即可算出前复权、后复权价。",
            "intro": "复权因子按除权除息事件记录：某只股票在某天除权除息，就新增一行累计因子，一年一个文件、全部加起来不到 1 MB。读取全部年份，按股票和日期向前匹配最近一次除权记录（即 backward asof），就得到任意一天的因子：后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)。因子文件的代码后缀是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`，行情表中没有对应代码，映射时丢弃），用 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE` 映射到行情的 `.XSHG` / `.XSHE` / `.XBSE`，下面的示例代码已包含映射。",
            "kw": ["A股 复权因子 下载", "前复权 后复权 计算", "除权除息 数据 parquet",
                   "复权因子 免费", "A股 复权 历史数据"],
        },
        "en": {
            "name": "Adjustment factors (ex-date events)",
            "seo_title": "Free A-share adjustment factor data: forward and backward adjusted prices (Parquet)",
            "desc": "A-share adjustment factors: {ds_rows} ex-rights / ex-dividend records, one Parquet file per year. Read every year, match each bar to its latest factor, and compute forward or backward adjusted prices.",
            "intro": "Adjustment factors are recorded per ex-rights / ex-dividend event: when a stock goes ex, one row with its cumulative factor is added. One file per year, under 1 MB in total. Read every year and match each bar to the latest factor at or before its date (a backward asof join) to get the factor for any day: backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date). Factor files use `.SH` / `.SZ` / `.BJ` (plus a few `.NQ` rows with no bar counterpart, dropped when mapping), mapped `.SH→.XSHG`, `.SZ→.XSHE`, `.BJ→.XBSE` to the bar suffixes; the example below includes the mapping.",
            "kw": ["China A-share adjustment factor download", "forward backward adjusted price A-share",
                   "ex-dividend ex-rights data parquet", "China stock split adjustment factors"],
        },
        "notes": {
            "zh": [
                "事件表：读取全部年份，按 `(symbol, date)` 做 backward asof 取最近一次因子。",
                "后复权价 = 原始价 × `adj_factor`；前复权价 = 原始价 × f(t) / f(锚定日)；只作用于价格。",
                "代码后缀 `.SH` / `.SZ` / `.BJ` 映射为 `.XSHG` / `.XSHE` / `.XBSE`；少量 `.NQ` 行不参与映射。",
                "`2011.parquet` 含 1900-01-01 的初始结转行；从未除权的股票按 1.0。",
            ],
            "en": [
                "Event table: read every year and backward-asof join on `(symbol, date)` to get the latest factor.",
                "Backward-adjusted = raw x `adj_factor`; forward-adjusted = raw x f(t) / f(anchor date); prices only.",
                "Map `.SH` / `.SZ` / `.BJ` to `.XSHG` / `.XSHE` / `.XBSE`; the few `.NQ` rows are left out.",
                "`2011.parquet` holds the 1900-01-01 opening rows; a stock with no factor row uses 1.0.",
            ],
        },
        "schema": [
            S("symbol", "string", "—", "6 位代码 + `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`），映射到行情的 `.XSHG` / `.XSHE` / `.XBSE`",
              "—", "6-digit code + `.SH` / `.SZ` / `.BJ` (= `.XSHG` / `.XSHE` / `.XBSE` in the bars)"),
            S("date", "date32", "日期", "除权除息日（因子生效日）", "date", "Ex-date (factor effective date)"),
            S("adj_factor", "double", "倍数", "累计因子，上市首日 = 1.0", "ratio", "Cumulative factor, 1.0 on listing day"),
        ],
        "example": """import polars as pl

# daily bars for one year
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# factors: read ALL years and map .SH/.SZ/.BJ -> .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\\.SH$", ".XSHG")
                         .str.replace(r"\\.SZ$", ".XSHE")
                         .str.replace(r"\\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG")
        .select(["symbol", "date", "close", "adj_factor", "close_hfq"]).tail())""",
    },
    {
        "id": "auction-open",
        "kind": "quote",
        "prefix": "stock/auction_open/",
        "path": "stock/auction_open/<YYYY>.parquet",
        "coverage": "years",
        "update": ("每交易日更新", "Updated every trading day"),
        "range_note": {
            "zh": "全天停牌的股票当天没有记录。北交所缺 2025 年 9 月 8 日和 10 月 31 日两天。",
            "en": "Stocks suspended all day have no row. The Beijing exchange is missing 2025-09-08 and 2025-10-31.",
        },
        "zh": {
            "name": "开盘集合竞价（{ds_y0}–{ds_y1}）",
            "seo_title": "A 股开盘集合竞价数据免费下载：竞价成交价、成交量、成交额（Parquet）",
            "desc": "沪深北每只股票每天的开盘集合竞价结果：成交价、成交量、成交额。{ds_start} 至 {ds_end}，{ds_rows} 行，一年一个 Parquet 文件，免费下载，每个交易日更新。",
            "intro": "沪深北每只股票每天的开盘竞价结果：成交价、成交量、成交额。2025 年 1 月 16 日起，每个交易日更新，一年一个文件。2025 年的 `09:30` 分钟线混有开盘后的成交，做竞价研究请用这张表。",
            "kw": ["A股 集合竞价 数据 下载", "开盘集合竞价 成交量 历史数据", "竞价成交额 parquet",
                   "集合竞价 量化 回测", "A股 竞价 数据 免费"],
        },
        "en": {
            "name": "Opening call auction ({ds_y0}–{ds_y1})",
            "seo_title": "Free China A-share opening call auction data: price, volume, turnover (Parquet)",
            "desc": "Opening call-auction price, volume and turnover for every Shanghai, Shenzhen and Beijing stock, {ds_start} to {ds_end}: {ds_rows} rows, one Parquet file per year, free, updated every trading day.",
            "intro": "The opening call-auction result of every Shanghai, Shenzhen and Beijing stock on every trading day: matched price, volume and turnover. It starts on 2025-01-16, is updated every trading day and comes as one file per year. The 2025 `09:30` minute bars also contain trades made just after the open, so use this table for auction research.",
            "kw": ["China A-share call auction data", "opening auction volume history",
                   "A-share opening auction parquet", "free call auction data download"],
        },
        "notes": {
            "zh": [
                "竞价没有成交的股票，成交量为 0，价格为空。全天停牌的股票当天没有记录。",
                "2025 年的 `09:30` 分钟线混有开盘后的成交，做竞价研究请用这张表。",
                "北交所缺 2025 年 9 月 8 日和 10 月 31 日两天。",
            ],
            "en": [
                "If a stock had no auction trade, volume is 0 and price is empty. Stocks suspended all day have no row.",
                "The 2025 `09:30` minute bars also contain trades made just after the open; use this table for auction research.",
                "The Beijing exchange is missing 2025-09-08 and 2025-10-31.",
            ],
        },
        "schema": [
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG` / `.XSHE` / `.XBSE`",
              "—", "6-digit code + `.XSHG` / `.XSHE` / `.XBSE`"),
            S("price", "double", "元", "竞价成交价；竞价没有成交时为空", "CNY", "Auction price; empty if there was no auction trade"),
            S("volume", "int64", "股", "竞价成交量；竞价没有成交时为 0", "shares", "Auction volume; 0 if there was no auction trade"),
            S("amount", "double", "元", "竞价成交额", "CNY", "Auction turnover"),
            S("at_open_price", "bool", "—", "成交额是否等于开盘价 × 成交量，绝大多数为“是”",
              "—", "Whether turnover equals open price x volume; true for nearly all rows"),
        ],
        "example": """import polars as pl

auc = pl.read_parquet("stock/auction_open/2025.parquet")
day = (auc.filter(pl.col("date") == pl.date(2025, 5, 30))
          .sort("amount", descending=True))
print(day.head())""",
    },
    {
        "id": "etf-1m",
        "kind": "quote",
        "prefix": "etf/1m/",
        "path": "etf/1m/<YYYY>/<YYYY-MM>.part-NN.parquet",
        "coverage": "years",
        "update": ("每交易日更新", "Updated every trading day"),
        "zh": {
            "name": "ETF 1 分钟 K 线（{ds_y0}–{ds_y1}）",
            "seo_title": "ETF 1 分钟 K 线历史数据免费下载（{ds_y0}–{ds_y1}，含退市，Parquet）",
            "desc": "沪深全部 ETF（含已退市）的 1 分钟 K 线，{ds_start} 至 {ds_end}，{ds_rows} 行，按月拆分的 Parquet 文件，免费下载，每个交易日更新。",
            "intro": "沪深每只 ETF（含已退市）从 {ds_y0} 年起的 1 分钟 K 线，股票、债券、商品、跨境、货币 ETF 都有，新上市的当天收录。列、单位和代码写法与股票 1 分钟线完全一样，同一套代码就能读。按月分文件，单个都小于 48 MB。",
            "kw": ["ETF 1分钟K线", "ETF 分钟数据 下载", "ETF 历史分钟线 免费", "510300 1分钟数据",
                   "ETF 日内 回测 数据", "ETF 分钟线 parquet"],
        },
        "en": {
            "name": "ETF 1-minute bars ({ds_y0}–{ds_y1})",
            "seo_title": "Free China ETF 1-minute bar history ({ds_y0}–{ds_y1}, incl. delisted, Parquet)",
            "desc": "1-minute bars for every Shanghai and Shenzhen ETF, delisted ones included, {ds_start} to {ds_end}: {ds_rows} rows in monthly Parquet files, free, updated every trading day.",
            "intro": "1-minute bars for every Shanghai and Shenzhen ETF since {ds_y0}, delisted ones included: equity, bond, commodity, cross-border and money-market funds. New listings are added on their first trading day. Columns, units and symbol format are the same as the stock 1-minute bars, so the same code reads both. Files are split by month, each under 48 MB.",
            "kw": ["China ETF 1-minute data download", "CSI 300 ETF minute bars", "free China ETF intraday data",
                   "ETF minute bars parquet"],
        },
        "notes": {
            "zh": [
                "`ts` 是 K 线结束时刻，每天 241 根；开盘后停牌一小时的 ETF，当天是 180 根。",
                "价格不复权，ETF 分红或份额拆分时会有跳空。",
                "当天第一笔成交之前的 K 线用昨收填价、成交量为 0。计算日内最高最低价时，请排除成交量为 0 的 K 线。",
                "2018 年 10 月 25 日及以前，上交所 ETF `15:00` 的收盘价和日线收盘价可能略有差别，多数差 0.001 元。",
                "2019 年至 2021 年 7 月，约 3% 的 ETF 日最高价或最低价与日线略有出入。",
                "2015-03-05、2015-04-28、2015-07-01、2016-01-22、2020-02-25 这五天，部分 ETF 的成交量和日线对不上。",
            ],
            "en": [
                "`ts` is the bar END time, 241 bars per day; an ETF halted for the first hour has 180 bars that day.",
                "Prices are unadjusted, so distributions and share splits show up as gaps.",
                "Bars before the first trade of the day carry the previous close with zero volume. Exclude zero-volume bars when you compute intraday highs and lows.",
                "Up to 2018-10-25, the `15:00` close of Shanghai ETFs can differ slightly from the daily close, mostly by CNY 0.001.",
                "From 2019 to July 2021, about 3% of ETF-days have a high or low that differs slightly from the daily bar.",
                "On 2015-03-05, 2015-04-28, 2015-07-01, 2016-01-22 and 2020-02-25, volumes of some ETFs do not match the daily bars.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "K 线**结束**时刻的 Unix 毫秒（UTC 时间轴，北京时间 = UTC+8）",
              "milliseconds", "Bar **END** time in Unix milliseconds (UTC axis; Beijing = UTC+8)"),
            S("symbol", "string", "—", "6 位代码 + `.XSHG`（上交所）/ `.XSHE`（深交所）",
              "—", "6-digit code + `.XSHG` (Shanghai) / `.XSHE` (Shenzhen)"),
            S("open", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("high", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("low", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("close", "double", "元", "不复权原始价", "CNY", "Raw, unadjusted price"),
            S("volume", "double", "份", "成交量（份）", "units", "Volume in fund units"),
            S("amount", "double", "元", "成交额（元）", "CNY", "Turnover in CNY"),
        ],
        "example": """import polars as pl

# one month of ETF minute bars, CSI 300 ETF only
bars = pl.read_parquet("etf/1m/2024/2024-03.part-*.parquet")
one = (bars.filter(pl.col("symbol") == "510300.XSHG")
           .with_columns(pl.from_epoch("ts", time_unit="ms")
                           .dt.replace_time_zone("UTC")
                           .dt.convert_time_zone("Asia/Shanghai")
                           .alias("time")))
print(one.select("time", "open", "high", "low", "close", "volume").head())""",
    },
    {
        "id": "index-1d",
        "kind": "index",
        "prefix": "index/1d/",
        "path": "index/1d/<code>.parquet",
        "coverage": "index",
        "update": ("批量更新", "Updated in batches"),
        "zh": {
            "name": "宽基指数日线（{ds_files} 个指数）",
            "seo_title": "A 股宽基指数日线免费下载：上证指数、沪深 300、中证 1000 等（Parquet）",
            "desc": "{ds_files} 个 A 股宽基指数日线，{ds_start} 至 {ds_end}，{ds_rows} 行，一个指数一个 Parquet 文件；列为 date + 开高低收 + 成交量 + 成交额。",
            "intro": "上证指数、沪深 300、科创 50、中证 1000、中证 500、深证成指、创业板指、国证 2000 与中证 2000 的日线，每个指数一个文件，最早从 2005 年起。文件名采用常见指数代码格式（如 `000300.SH`、`399001.SZ`、`932000.CSI`），打开就能和个股日线一起做基准对比。",
            "kw": ["上证指数 历史数据 下载", "沪深300 日线 parquet", "中证1000 中证500 指数数据",
                   "创业板指 科创50 日线", "A股 宽基指数 历史行情"],
        },
        "en": {
            "name": "Broad-market index daily bars ({ds_files} indices)",
            "seo_title": "Free China A-share index daily bars: SSE Composite, CSI 300, CSI 1000 and more (Parquet)",
            "desc": "Daily bars for {ds_files} China A-share broad indices, {ds_start} to {ds_end}: {ds_rows} rows, one Parquet file per index, with date + OHLC + volume + turnover.",
            "intro": "Daily bars for SSE Composite, CSI 300, STAR 50, CSI 1000, CSI 500, SZSE Component, ChiNext, CNI 2000 and CSI 2000, one file per index, starting as early as 2005. File names use the familiar index codes (e.g. `000300.SH`, `399001.SZ`, `932000.CSI`), ready to serve as benchmarks next to the stock bars.",
            "kw": ["CSI 300 daily historical data parquet", "SSE Composite history download",
                   "CSI 1000 CSI 500 ChiNext STAR 50 data", "China A-share broad index daily bars"],
        },
        "notes": {
            "zh": [
                "`open/high/low/close` 为指数点位。",
                "深市指数的 `volume` / `amount` 为成分股口径。",
                "文件名后缀为 `.SH` / `.SZ` / `.CSI`。",
            ],
            "en": [
                "`open/high/low/close` are index points.",
                "Shenzhen index `volume` / `amount` cover constituents.",
                "File suffixes are `.SH` / `.SZ` / `.CSI`.",
            ],
        },
        "schema": [
            S("date", "date32", "日期", "交易日", "date", "Trading date"),
            S("open", "double", "指数点", "开盘点位", "index points", "Opening level"),
            S("high", "double", "指数点", "最高点位", "index points", "High level"),
            S("low", "double", "指数点", "最低点位", "index points", "Low level"),
            S("close", "double", "指数点", "收盘点位", "index points", "Closing level"),
            S("volume", "double", "股", "成交量（股）；深市指数为成分股口径", "shares", "Volume in shares; constituents for Shenzhen indices"),
            S("amount", "double", "元", "成交额（元）；深市指数为成分股口径", "CNY", "Turnover in CNY; constituents for Shenzhen indices"),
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
        "update": ("批量更新", "Updated in batches"),
        "zh": {
            "name": "宽基指数 1 分钟线（{ds_codes} 个指数）",
            "seo_title": "A 股指数 1 分钟 K 线免费下载：上证指数、沪深 300、创业板指等（Parquet）",
            "desc": "{ds_codes} 个 A 股宽基指数的 1 分钟 K 线，{ds_start} 至 {ds_end}，{ds_rows} 行，每个指数一年一个文件，与个股分钟线同一套 8 列。",
            "intro": "上证指数、沪深 300、科创 50、中证 1000、深证成指与创业板指的 1 分钟 K 线，每个指数一个目录、一年一个 Parquet 文件（`index/1m/<code>/<YYYY>.parquet`）。列与个股 1 分钟线完全一致，`ts` 同样是 K 线结束时刻、每天 241 根，同一套读取代码就能把指数和个股分钟线放在一起分析。",
            "kw": ["上证指数 分钟线 下载", "沪深300 1分钟K线 parquet", "中证1000 创业板指 分钟线",
                   "A股 指数 日内行情", "科创50 1分钟数据"],
        },
        "en": {
            "name": "Broad-market index 1-minute bars ({ds_codes} indices)",
            "seo_title": "Free China A-share index 1-minute bars: SSE Composite, CSI 300, ChiNext and more (Parquet)",
            "desc": "1-minute bars for {ds_codes} China A-share broad indices, {ds_start} to {ds_end}: {ds_rows} rows, one file per index per year, the same 8 columns as the stock minute bars.",
            "intro": "1-minute bars for SSE Composite, CSI 300, STAR 50, CSI 1000, SZSE Component and ChiNext: one directory per index with one Parquet file per year (`index/1m/<code>/<YYYY>.parquet`). The columns match the stock 1-minute bars exactly, with `ts` as the bar END time and 241 bars a day, so one loader handles index and stock minute bars together.",
            "kw": ["CSI 300 1-minute bars parquet", "SSE Composite intraday minute data",
                   "ChiNext STAR 50 CSI 1000 minute bars", "China A-share index 1-minute download"],
        },
        "notes": {
            "zh": [
                "`ts` 为 K 线结束时刻，每天 241 根。",
                "`open/high/low/close` 为指数点位；`symbol` 用 `.SH` / `.SZ` 后缀。",
                "科创 50（`000688.SH`）的成交量 / 成交额以 `index/1d` 为准。",
                "各指数起始日期不同。",
            ],
            "en": [
                "`ts` is the bar END time, 241 bars per day.",
                "`open/high/low/close` are index points; `symbol` uses `.SH` / `.SZ`.",
                "For STAR 50 (`000688.SH`) take volume / turnover from `index/1d`.",
                "Each index has its own start date.",
            ],
        },
        "schema": [
            S("ts", "int64", "毫秒", "K 线**结束**时刻的 Unix 毫秒（UTC 时间轴），每天 241 根", "milliseconds",
              "Bar **END** time in Unix milliseconds (UTC axis), 241 bars per day"),
            S("symbol", "string", "—", "指数代码 + `.SH` / `.SZ`", "—",
              "Index code + `.SH` / `.SZ`"),
            S("open", "double", "指数点", "开盘点位", "index points", "Opening level"),
            S("high", "double", "指数点", "最高点位", "index points", "High level"),
            S("low", "double", "指数点", "最低点位", "index points", "Low level"),
            S("close", "double", "指数点", "收盘点位", "index points", "Closing level"),
            S("volume", "double", "股", "成交量（股）；科创 50 的量额以 `index/1d` 为准",
              "shares", "Volume in shares; for STAR 50 use `index/1d`"),
            S("amount", "double", "元", "成交额（元）；科创 50 的量额以 `index/1d` 为准",
              "CNY", "Turnover in CNY; for STAR 50 use `index/1d`"),
        ],
        "example": """import polars as pl

bars = pl.read_parquet("index/1m/000300.SH/2024.parquet")
hs300 = (bars.with_columns(
            pl.from_epoch("ts", time_unit="ms")
              .dt.replace_time_zone("UTC")
              .dt.convert_time_zone("Asia/Shanghai")
              .alias("dt"))
         .select(["dt", "open", "high", "low", "close", "volume"]))
print(hs300.head())""",
    },
]
