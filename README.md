<div align="center">

**简体中文** | [English](README.en.md) | [English Data Portal](https://insogao.github.io/a-stock-quark/en/)

# a-stock-quark · A 股全市场免费量化数据集（历史行情 + 高频逐笔）

**2011 年至今 · 沪深北全市场含退市 · 分钟级/分时 1 分钟线（241 根/日）+ 日线 + 宽基指数 · 另附 Level-2 十档盘口与逐笔 tick 高频数据（含 ETF 与可转债）· Parquet 离线下载 · 免费免积分 · 无需注册 / API Key · 方便回测 · 每日更新**

<p>
  <a href="https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8"><img src="https://img.shields.io/badge/免费下载-夸克网盘直达-0052FF?style=for-the-badge" alt="夸克网盘免费下载"></a>
  <a href="https://insogao.github.io/a-stock-quark/"><img src="https://img.shields.io/badge/数据网站-字段与覆盖总览-0E8A16?style=for-the-badge" alt="数据网站"></a>
  <a href="https://github.com/insogao/a-stock-quark/stargazers"><img src="https://img.shields.io/github/stars/insogao/a-stock-quark?style=for-the-badge&color=F59E0B" alt="GitHub Stars"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/覆盖-沪深北全市场·含退市-2ea44f" alt="全市场含退市">
  <img src="https://img.shields.io/badge/1分钟线-2011至今·每天241根-2ea44f" alt="2011 年至今完整 1 分钟线">
  <img src="https://img.shields.io/badge/格式-Parquet·单文件48MB以内-3776AB" alt="Parquet 按需下载">
  <img src="https://img.shields.io/badge/校验-逐文件SHA256-6366F1" alt="逐文件校验">
  <img src="https://img.shields.io/badge/同步-本地AI助手一句话同步-0EA5E9" alt="AI 助手同步">
  <img src="https://img.shields.io/badge/费用-免费·无需注册-success" alt="免费无需注册">
</p>

<p>
  <a href="#立即免费获取">下载</a> ·
  <a href="#为什么选这份数据">亮点</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#网盘目录结构">包含哪些数据</a> ·
  <a href="#字段说明">字段说明</a> ·
  <a href="#读取示例">读取示例</a> ·
  <a href="使用方法.md">AI 同步指南</a> ·
  <a href="#english-quick-summary">English Summary</a>
</p>

</div>

---

## 立即免费获取

| 资源 | 内容 | 入口 |
|---|---|---|
| **A 股主数据集** | 股票分钟级 1 分钟线 / 日线、**2015 年起的 ETF 1 分钟线**、复权因子、宽基指数（上证、沪深300、中证500、中证1000、科创50、创业板指等），以及证券主表（含退市）、ST、停牌、涨跌停价、每日股本与市值、申万行业、筹码分布、限售解禁、股东增减持，**新增按公告日对齐的财报、每日 PE/PB/PS、业绩预告快报与分红**，方便回测 | 👉 [**打开夸克网盘**](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)（自动填入提取码 `D7f8`） |
| **数据网站** | 每张表的字段、单位、分年覆盖、校验结果和可运行的读取代码，每天随数据自动刷新 | 👉 [**insogao.github.io/a-stock-quark**](https://insogao.github.io/a-stock-quark/)（[English](https://insogao.github.io/a-stock-quark/en/)） |
| **年包和双月包** | 2011 到 2026 年一年一个包，2027 年起每两个月一个包，适合网盘空间不够、或只要某几年的用户 | 👉 [**选择分包**](#packs) |
| **附赠 · Level-2 高频数据（十档盘口与逐笔 tick）** | 2026 年 9–11 月全市场十档盘口快照、逐笔委托与逐笔成交（CSV 版含股票、ETF 与可转债），同样免费 | 👉 [**打开夸克网盘**](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV)（自动填入提取码 `dZqV`） |
| **A 股财经新闻语料库** | 2021 年至今约 1410 万条中文财经文本：快讯（含正文）、上市公司公告标题与 PDF 链接、新闻标题、新闻联播文字稿，每日更新，适合情感分析、舆情因子与大模型训练 | 👉 [**打开夸克网盘**](https://pan.quark.cn/s/f7df62152196?pwd=9J1X)（自动填入提取码 `9J1X`）· [字段与说明](https://insogao.github.io/a-stock-quark/news-corpus.html) |
| **量化策略论文库** | 3,501 篇量化论文，每篇配中文标题和一句话内容，按因子、动量、盘口、机器学习、组合等 14 类分好；342 篇用 A 股数据，932 篇附 PDF | 👉 [**打开夸克网盘**](https://pan.quark.cn/s/3b972942aeda?pwd=NuRa)（自动填入提取码 `NuRa`）· [在线搜索和筛选](https://insogao.github.io/a-stock-quark/papers.html) |

> 💡 **没找到想要的数据？** [提交数据需求](https://github.com/insogao/a-stock-quark/issues/new?template=1-data-request.yml)，说说想要的品种、频率和时间段；已有相同需求的点个 👍，票数高的优先考虑。

<!-- DATA_STATUS_START -->
> **数据时间范围与状态**（每个交易日收盘后自动刷新）：![数据范围 2011-01-04 至 2026-12-31](https://img.shields.io/badge/数据范围-2011--01--04%20~%202026--12--31-brightgreen) · 行情覆盖 **`2011-01-04` 至 `2026-12-31`**（宽基指数日线自 `2005-01-04` 起） · 共 `1734` 个文件（`44.77 GB`）· 最近更新于 **`2027-01-02 19:03`**（北京时间）
<!-- DATA_STATUS_END -->

<a id="packs"></a><a id="月度包网盘空间不够的用户看这里"></a>

## 年包和双月包（网盘空间不够的用户看这里）

<!-- PACKS_START -->
主数据集约 45 GB，每天更新，链接不变。网盘空间不够，或者只要某几年，可以按下面的分包来存，每个包一个链接：

- **年包**：2011 到 2026 年，一年一个，1.4–5 GB。
- **双月包**：2027 年起，每两个月一个，只放这两个月的数据，当期的每个交易日更新。2027 年结束后，会再出一个 2027 年的整年包。

年包和双月包的目录、格式和主数据集一样，多个包放进同一个文件夹就能一起用（整年包出来后，请用它替换同一年的双月包）。单个文件都小于 50 MB，方便 AI 助手自动下载。

| 分包 | 大小 | 网盘地址 |
|---|---|---|
| 2027 年 1–2 月 | 每个交易日更新 | 1 月首个交易日后开放 |
| 2026 年 | 5.0 GB | [打开夸克网盘](https://pan.quark.cn/s/72dcb6220e50?pwd=V87K) |
| 2025 年 | 4.6 GB | [打开夸克网盘](https://pan.quark.cn/s/add8f24b726d?pwd=ASZk) |
| 2024 年 | 4.2 GB | [打开夸克网盘](https://pan.quark.cn/s/9824ce7b623b?pwd=j9Gb) |
| 2023 年 | 3.9 GB | [打开夸克网盘](https://pan.quark.cn/s/ff20ff3ab580?pwd=BhRa) |
| 2022 年 | 3.8 GB | [打开夸克网盘](https://pan.quark.cn/s/729917c9a5e1?pwd=n4WJ) |
| 2021 年 | 3.4 GB | [打开夸克网盘](https://pan.quark.cn/s/8c5879ce2184?pwd=jrZ4) |
| 2020 年 | 3.1 GB | [打开夸克网盘](https://pan.quark.cn/s/8fdfa715f603?pwd=frac) |
| 2019 年 | 2.6 GB | [打开夸克网盘](https://pan.quark.cn/s/800c2ecbb1ce?pwd=cM35) |
| 2018 年 | 2.3 GB | [打开夸克网盘](https://pan.quark.cn/s/e47c90b4b348?pwd=uxVS) |
| 2017 年 | 2.2 GB | [打开夸克网盘](https://pan.quark.cn/s/b32eb81d5a5b?pwd=1e2n) |
| 2016 年 | 2.1 GB | [打开夸克网盘](https://pan.quark.cn/s/cde09cef52d1?pwd=SbVh) |
| 2015 年 | 2.0 GB | [打开夸克网盘](https://pan.quark.cn/s/241ac83be8ba?pwd=cHwX) |
| 2014 年 | 1.6 GB | [打开夸克网盘](https://pan.quark.cn/s/c54eb43ea379?pwd=qpad) |
| 2013 年 | 1.6 GB | [打开夸克网盘](https://pan.quark.cn/s/e01a028cd430?pwd=yea9) |
| 2012 年 | 1.4 GB | [打开夸克网盘](https://pan.quark.cn/s/f3c273a6a091?pwd=5YyU) |
| 2011 年 | 1.4 GB | [打开夸克网盘](https://pan.quark.cn/s/0f2a60562aba?pwd=MtTm) |
<!-- PACKS_END -->

**转存到自己的网盘**：把链接发给装好夸克网盘 Skill 的 AI 助手，说一句"把这个链接转存到我的夸克网盘"即可。对应的命令是：

```bash
node "<path/to/quark-drive.cjs>" saveas --url "<分包链接>"
```

命令需要先扫码登录夸克网盘，文件会保存到你自己的网盘里。不用 AI 也可以：直接打开链接，点"保存到网盘"。

## English Quick Summary

**a-stock-quark** is a free, open **China A-share historical & high-frequency market dataset** in Apache Parquet — **offline download, no registration, no API key**, updated after every trading close and ready for backtesting.

- **Full-market coverage (SSE / SZSE / BSE, including delisted stocks)**: Complete **1-minute OHLCV bars** (241 bars/day since 2011, `09:30` opening call auction to `15:00` close), **daily OHLCV bars**, **ex-dividend adjustment factors**, **broad-market indices** (SSE Composite, CSI 300, CSI 500, CSI 1000, CSI 2000, STAR 50, ChiNext, SZSE Component, CNI 2000), and **point-in-time reference tables** (securities master with listing/delisting dates, trading calendar, ST/*ST intervals, daily price limits, suspensions, share capital & daily market cap/turnover, Shenwan 2014/2021 industry classifications, chip distribution, restricted share unlock schedules, shareholder trades, BSE legacy code map).
- **Modular Parquet & SHA256 verified**: Every file is under 48 MB for selective download by year or month, ready for **Polars, DuckDB, PyArrow, and pandas**, with per-file SHA256 verification via `manifest.json` and incremental sync via [`sync_datahub.py`](sync_datahub.py).
- **Direct free downloads (passcode pre-filled)**:
  - **Main A-Share Dataset**: [Open Quark Drive](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8) (passcode `D7f8`)
  - **Bonus · Level-2 High-Frequency Data (10-Level Order Book & Tick, Sep–Nov 2026; CSV incl. ETF & convertible bonds)**: [Open Quark Drive](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV) (passcode `dZqV`)
- **Full English documentation**: See **[README.en.md](README.en.md)**, the **[English Data Portal](https://insogao.github.io/a-stock-quark/en/)** (live counts, schemas, yearly coverage, code examples), and **[llms.txt](https://insogao.github.io/a-stock-quark/llms.txt)** for AI agents.

## 为什么选这份数据

- **全市场，含退市**：沪深北全部 A 股，已退市公司完整保留，配齐上市 / 退市日、ST 区间、停牌、涨跌停价。回测不会只看到"活下来的股票"，避开幸存者偏差（只用现存股票回测会把收益算高）。
- **完整的 1 分钟线**：2011 年至今，每个交易日 241 根，从 `09:30` 开盘集合竞价到 `15:00` 收盘。
- **每日更新**：每个交易日收盘后追加当天数据，往年、往月的文件归档后内容不变，增量同步只拉新东西。
- **逐文件校验**：网盘根目录的文件清单 `manifest.json` 记录每个文件的大小、行数、日期范围和 SHA256 指纹（文件的"数字指纹"，下载后一比对就知道是否完整无损）。
- **按需下载**：每个文件都在 48 MB 以内，按年、按月挑着下，不用一次拖几十 GB。
- **统一格式**：1 分钟线与日线列完全一致（8 列），Polars / DuckDB / pandas 直接读。
- **参考表齐全**：宽基指数、每日股本与市值、申万行业（2014 / 2021 两版）、每日筹码分布、限售解禁计划、股东增减持，带公告日期，回测只用当时已公开的信息。
- **AI 助手可直接同步**：把仓库链接发给本地 AI 助手，一句话就能按需下载、校验、每天增量更新。

<p align="center">
  <img src="assets/coverage_by_year.png" alt="每年有行情的 A 股数量（含已退市）" width="760">
</p>

| | 本数据集 | 自己抓取整理 |
|---|---|---|
| **费用** | 免费，无需注册 | 自建脚本、处理限流和接口变动 |
| **1 分钟线** | 2011 年至今，每天 241 根 | 历史长度和完整度取决于来源 |
| **退市股** | 完整保留，附上市 / 退市日与 ST 区间 | 需要额外收集已退市名单 |
| **更新** | 每个交易日收盘后自动追加 | 需要自建定时任务和容错 |
| **格式与校验** | 统一 Parquet，逐文件 SHA256 | 需要自己清洗、对齐、核对 |

---

## 快速开始

### 30 秒上手：先下 1 个日线文件

打开网盘进入 `stock/1d/`，下载 `2024.parquet`（全市场一整年日线，一个文件），放到当前目录，`pip install pandas pyarrow` 后运行：

```python
import pandas as pd

df = pd.read_parquet("2024.parquet")
df["date"] = pd.to_datetime(df["ts"], unit="ms").dt.date   # ts 是毫秒时间戳，转成日期
cols = ["date", "symbol", "open", "high", "low", "close", "volume", "amount"]
print(df.loc[df["symbol"] == "600000.XSHG", cols].head().to_string(index=False))
```

输出：

```text
      date      symbol  open  high  low  close     volume      amount
2024-01-02 600000.XSHG  6.63  6.65 6.60   6.60 22066700.0 146066304.0
2024-01-03 600000.XSHG  6.59  6.65 6.59   6.64 18203600.0 120639706.0
2024-01-04 600000.XSHG  6.64  6.67 6.55   6.62 28885900.0 190580610.0
2024-01-05 600000.XSHG  6.60  6.76 6.59   6.68 44421300.0 296976886.0
2024-01-08 600000.XSHG  6.68  6.71 6.56   6.59 37520300.0 247977825.0
```

### 让本地 AI 助手自动同步

把本仓库链接或 [使用方法.md](使用方法.md) 发给本地 AI 助手（Claude Code / Codex / OpenCode 等），说一句：

> "按 `a-stock-quark` 的说明，帮我把日线、复权因子和交易日历同步到 `./a-stock-data`。"

AI 会按需下载你要的目录，逐个文件校验 SHA256；之后每个交易日重跑一次，只下载新增和更新的文件。完整步骤见 [使用方法.md](使用方法.md) 或网站的[给 AI 助手](https://insogao.github.io/a-stock-quark/ai-agents.html)页面。

<details>
<summary>自己在命令行同步（一行命令，Windows / macOS / Linux 通用）</summary>

```bash
python sync_datahub.py --cli "<path/to/quark-drive.cjs>" --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" --local-dir "./a-stock-data" --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet
```

只要财报和每日估值，换成下面的路径；写 `--prefix fundamental/` 则包含全部基本面数据：

```bash
python sync_datahub.py --cli "<path/to/quark-drive.cjs>" --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" --local-dir "./a-stock-data" --prefix fundamental/financials_pit/ --prefix fundamental/valuation_daily/
```

- `--cli` 是夸克网盘官方工具 [`quark-clouddrive/quarkclouddrive_offical`](https://github.com/quark-clouddrive/quarkclouddrive_offical) 的命令行入口 `quark-drive.cjs`，配置方法见 [使用方法.md](使用方法.md)。
- `--prefix` 可以写多个，只同步这些路径；去掉全部 `--prefix` 就同步全部数据。
- 日常更新重跑同一条命令即可。

</details>

---

## 网盘目录结构

以下是夸克网盘里的数据目录，全部为 Parquet 文件：

```text
manifest.json                               # 文件清单：每个文件的大小、行数、日期范围、SHA256
stock/
  1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # 1 分钟线，每月按体积拆成若干个 48 MB 以内的文件
  1d/<YYYY>.parquet                         # 日线，一年一个文件
  adj_factor/<YYYY>.parquet                 # 复权因子（除权除息事件），一年一个文件
  auction_open/<YYYY>.parquet               # 开盘集合竞价：成交价、成交量、成交额（2025 年起）
etf/
  1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # ETF 1 分钟线（2015 年起，含已退市），格式同股票 1 分钟线
index/
  1d/<code>.parquet                         # 宽基指数日线，一个指数一个文件
  1m/<code>/<YYYY>.parquet                  # 宽基指数 1 分钟线，一个指数一年一个文件
reference/
  trade_calendar.parquet                    # 交易日历
  securities_master.parquet                 # 证券主表（含退市）：上市 / 退市日、板块、退市原因
  name_history.parquet                      # 简称变更
  st_history.parquet                        # ST / *ST 区间
  price_limits/<YYYY>.parquet               # 每日涨跌停价
  share_capital.parquet                     # 股本变更（带公告日期）
  share_capital_daily/<YYYY>.parquet        # 每日股本与市值
  bse_code_map.parquet                      # 北交所新旧代码对照
  suspensions.parquet                       # 停牌日记录
  stock_1m_gaps.parquet                     # 分钟线无交易日说明（停牌、上市前、退市后）
  sw_member_2014.parquet                    # 申万行业 2014 版
  sw_member_2021.parquet                    # 申万行业 2021 版
  chip_distribution_daily/<YYYY>.parquet    # 每日筹码分布
  share_unlock_schedule/<YYYY>.parquet      # 限售解禁（含已公告的未来解禁计划）
  shareholder_trades.parquet                # 股东增减持
fundamental/
  financials_pit/<YYYY>.parquet             # 财务数据（三大报表核心科目 + 指标），按可用日分年，保留历次修订
  valuation_daily/<YYYY>.parquet            # 每日估值：PE / PB / PS / 股息率 / 总市值（2027 年起每半年一个文件）
  earnings_forecast/<YYYY>.parquet          # 业绩预告
  earnings_express/<YYYY>.parquet           # 业绩快报
  dividends/<YYYY>.parquet                  # 分红送转：预案、股东大会、实施各一行
```

各表的行数、日期范围与分年覆盖见[数据集总览](https://insogao.github.io/a-stock-quark/datasets/)，每天随数据自动刷新。

---

## 基本面数据：财报、估值、预告、分红

放在主数据集的 `fundamental/` 目录，不用另外找链接。**每条记录都标了哪天才能用**，回测时不会提前看到还没公布的财报。

| 目录 | 内容 | 起始 | 规模 |
|---|---|---|---|
| `financials_pit/` | 营收、利润、扣非、资产负债、现金流、ROE、ROIC、毛利率、净利率、同比，另有单季值和滚动四季（TTM） | 1995 年 | 约 35 万条 |
| `valuation_daily/` | 每只股票每天的 PE、PB、PS、股息率、总市值 | 2011 年 | 约 1,440 万条 |
| `earnings_forecast/` | 业绩预告：预增 / 预减 / 扭亏等类型、利润区间、变动原因 | 2002 年 | 约 12.5 万条 |
| `earnings_express/` | 业绩快报：正式财报之前的营收、利润、净资产 | 2005 年 | 约 2.8 万条 |
| `dividends/` | 分红送转：预案、股东大会通过、实施，含登记日、除权日、派息日 | 1991 年 | 约 27 万条 |

**时间字段怎么看**

| 字段 | 含义 |
|---|---|
| `report_period` | 报告期，如 `2026-09-30` |
| `announcement_date` | 公告日（精确到日，没有几点几分） |
| `revision_date` | 这一版数字的实际公告日，修订过的财报会晚于 `announcement_date` |
| `available_date` | **回测可用日**：公告后的下一个交易日 |
| `is_restatement` / `version_seq` | 是否为修订版 / 第几版（0 是首个版本） |
| `original_overwritten` | 首次公布的数字已被后来的更正覆盖，这一行是更正后的数字（约占 1.7%） |

回测时取某天能看到的最新财报：

```python
import polars as pl
from datetime import date

t = date(2024, 5, 6)
fin = (pl.scan_parquet("fundamental/financials_pit/*.parquet")
         .filter(pl.col("available_date") <= t)
         .sort("symbol", "report_period", "version_seq")
         .group_by("symbol", maintain_order=True).last()
         .collect())
print(fin.select("symbol", "report_period", "available_date", "roe", "net_profit_parent_yoy").head())
```

- 金额单位是元，ROE、毛利率、同比、股息率是百分数（`12.3` 就是 12.3%）。PE 为负表示亏损。
- 财报按**可用日**分年存放：一份老财报今年被修订，新版本会写进今年的文件，往年的文件不变。读取时把所有年份一起读。

---

## A 股财经新闻语料库

独立的一份网盘分享（0.84 GB），与行情数据的代码写法一致，可以直接关联。下面是截至 2026-12-22 的条数：

| 目录 | 内容 | 条数 | 字段 |
|---|---|---|---|
| `flash_news/<YYYY>/<YYYY-MM>.parquet` | 财经快讯（含正文，9 家媒体） | 7,318,059 | `time` `media` `channel` `title` `content` |
| `announcements/<YYYY>.parquet` | 上市公司公告标题与 PDF 链接 | 4,246,169 | `ann_date` `symbol` `name` `title` `url` |
| `headlines/<YYYY>.parquet` | 新闻标题 | 2,507,093 | `time` `media` `title` `url` |
| `cctv_news/<YYYY>.parquet` | 新闻联播文字稿 | 31,769 | `date` `title` `content` |

各媒体起始时间不同（5 家从 2024 或 2025 年开始），跨年比较数量时请按媒体统计。[打开网盘](https://pan.quark.cn/s/f7df62152196?pwd=9J1X) · [完整说明](https://insogao.github.io/a-stock-quark/news-corpus.html)

---

## 字段说明

### 行情：`stock/1m` 与 `stock/1d`（8 列，完全一致）

| 列 | 类型 | 单位 / 说明 |
|---|---|---|
| `ts` | int64 | Unix 毫秒时间戳（UTC，北京时间 = UTC+8）。1 分钟线是这根 K 线的**结束**时刻：`09:30` 为开盘集合竞价，`09:31` 覆盖 09:30:00–09:30:59，全天 241 根，最后一根 `15:00`。日线为当日 00:00 UTC |
| `symbol` | string | 6 位代码 + 交易所后缀：`.XSHG` 上交所、`.XSHE` 深交所、`.XBSE` 北交所，如 `600000.XSHG` |
| `open` / `high` / `low` / `close` | double | 元，不复权原始价 |
| `volume` | double | 股 |
| `amount` | double | 元 |

- 文件内按 `(symbol, ts)` 排序。
- 代码后缀：行情和参考表用 `.XSHG` / `.XSHE` / `.XBSE`；复权因子用 `.SH` / `.SZ` / `.BJ`，对应关系 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE`（另有几行 `.NQ` 新三板阶段的记录，行情里没有对应代码，读取时过滤掉即可）；指数用 `.SH` 上证 / `.SZ` 深证 / `.CSI` 中证。

### 指数

- `index/1d/<code>.parquet`：`date`（日期）+ `open/high/low/close/volume/amount`，价格为点位，`volume` 为股、`amount` 为元。
- `index/1m/<code>/<YYYY>.parquet`：与个股 1 分钟线同样的 8 列，`ts` 同样是 K 线结束时刻。

### 复权因子：`stock/adj_factor/<YYYY>.parquet`

三列：`symbol`、`date`（日期）、`adj_factor`（累计复权因子）。每只股票每次除权除息当天记一行。

1. **读取全部年份**：每个交易日取"当天或之前最近一次"除权记录的因子（下方代码用 Polars 的 `join_asof` 实现）。`2011.parquet` 里已带上每只股票 2011 年之前的最新因子，所以 2011 年起每天都能直接取到；从未除权除息的股票因子为 `1.0`。
2. **后复权价** = 原始价 × `adj_factor`，历史值固定不变；**前复权价** = 原始价 × 当日因子 ÷ 基准日因子（基准日一般取最新交易日），每次有新的除权除息时整段重算。
3. 复权只作用于价格，成交量、成交额、换手率不乘因子。

```python
# pip install polars；在数据根目录（例如 ./a-stock-data）下运行
import polars as pl

# 日线（一年一个文件），ts 转成日期
px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# 复权因子：读取全部年份，把后缀 .SH/.SZ/.BJ 统一成行情里的 .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\.SH$", ".XSHG")
                         .str.replace(r"\.SZ$", ".XSHE")
                         .str.replace(r"\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

# 每个交易日匹配"当天或之前最近一次"的因子，算后复权收盘价
# （新版 Polars 可能提示 Sortedness ... cannot be checked，上面已排好序，可以忽略）
px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG").select("date", "close", "adj_factor", "close_hfq").tail())
```

### 其他口径

- **停牌**：2026-10 起，全天停牌记在 `reference/suspensions.parquet`，每只股票哪些天没有分钟线、原因是什么（停牌、上市前、退市后）见 `reference/stock_1m_gaps.parquet`；在此之前，全天停牌在分钟线里表现为 241 根成交量为 0 的平盘 K 线。
- **涨跌停**：`reference/price_limits/` 给出每日涨跌停价，`limit_basis` 标明来源：`official` 交易所公布、`computed` 按规则计算、`none` 当日不设涨跌幅限制。
- **北交所**：现行代码为 `920xxx.XBSE`，新旧代码对照见 `reference/bse_code_map.parquet`；`reference/securities_master.parquet` 的 `pre_bse_cutoff_date` 之前，对应该股在原精选层 / 新三板的阶段。
- **按公告时点取数（防未来函数）**：带 `available_date` 的表用 `available_date <= t`，带 `ann_date` 的表用 `ann_date <= t`，回测只用到当时已经公开的信息。
- **校验**：下载后先比文件大小，再比 SHA256（对照 `manifest.json`）；同步脚本会自动完成。

---

## 读取示例

```python
# pip install polars；在数据根目录（例如 ./a-stock-data）下运行
import polars as pl

# 一个月的 1 分钟线：当月的几个文件一起读，筛出一只股票，ts 转北京时间
bars = (pl.scan_parquet("stock/1m/2024/2024-03.*.parquet")
          .filter(pl.col("symbol") == "600000.XSHG")
          .with_columns(pl.from_epoch("ts", time_unit="ms")
                          .dt.replace_time_zone("UTC")
                          .dt.convert_time_zone("Asia/Shanghai")
                          .alias("bar_end"))        # bar_end = 这根 K 线的结束时刻
          .collect())
print(bars.select("bar_end", "open", "high", "low", "close", "volume").head())
print("2024 年 3 月共", bars.height, "根 1 分钟 K 线")

# 一整年 1 分钟线：按目录扫描，只把需要的股票读进内存
year = (pl.scan_parquet("stock/1m/2024/*.parquet")
          .filter(pl.col("symbol") == "600000.XSHG")
          .collect())
print("2024 年全年共", year.height, "根")

# 参考表
master = pl.read_parquet("reference/securities_master.parquet")      # 证券主表（含退市）
chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")  # 每日筹码分布
unlock = pl.scan_parquet("reference/share_unlock_schedule/*.parquet")  # 限售解禁
trades = pl.read_parquet("reference/shareholder_trades.parquet")       # 股东增减持
print(master.filter(pl.col("delist_date").is_not_null()).height, "只已退市股票")
print(chip.filter(pl.col("symbol") == "600000.XSHG").collect().tail(3))
```

2024 年 3 月有 21 个交易日，上面会读到 21 × 241 = 5061 根。把某一天画出来就是这样：

<p align="center">
  <img src="assets/sample_1m_kline.png" alt="600000.XSHG 2024-10-08 的 241 根 1 分钟 K 线" width="760">
</p>

---

## 更新日志与反馈

完整更新记录见 [CHANGELOG.md](CHANGELOG.md)。想要新的数据，请[提交数据需求](https://github.com/insogao/a-stock-quark/issues/new?template=1-data-request.yml)；发现数据有误，请[反馈数据问题](https://github.com/insogao/a-stock-quark/issues/new?template=2-data-problem.yml)。

## 支持本项目

如果这份免费、日更的 A 股数据帮你省下了抓数据、洗数据的时间，欢迎点右上角的 ⭐ **Star** 收藏，方便下次找到，也是对每日更新最好的鼓励。

数据免费开放，欢迎用于学习、研究与策略开发。
