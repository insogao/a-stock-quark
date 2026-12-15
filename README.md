# a-stock-quark

<!-- DATA_STATUS_START -->
![数据更新](https://img.shields.io/badge/数据更新至-2026--12--15-brightgreen)

### 数据状态
| 指标 | 当前值 |
|---|---|
| 最新交易日 | `2026-12-15` |
| Manifest 版本 | `v2.20261215.183422` |
| 文件总数 / 总容量 | 1359 个数据文件（41.43 GB） |
| 最后更新时间（北京时间） | `2026-12-15T18:34:22+08:00` |
<!-- DATA_STATUS_END -->

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！

> **A 股全市场（含退市）2011 年至今的 1 分钟 K 线与日线 · Parquet · 夸克网盘免费下载 · 无需注册 · 每个交易日更新**

- **一键下载**：<https://pan.quark.cn/s/751796d2385a?pwd=b9dp>（链接已含提取码 `b9dp`，点开自动填入）
- **数据网站**：<https://insogao.github.io/a-stock-quark/> —— 每个数据集的字段、单位、分年覆盖、可运行的读取代码与校验结果，数字随清单每日自动生成；英文版在 `/en/`
- **Level-2 十档与逐笔（2026 年 9–11 月，免费）**：<https://pan.quark.cn/s/fb9b51845360?pwd=dZqV>（链接已含提取码 `dZqV`）

## 为什么选这份数据

- **全市场，含退市**：沪深北全部 A 股，已退市公司一个不少，配齐上市 / 退市日、ST 区间、停牌、涨跌停价，回测避开幸存者偏差；
- **完整的 1 分钟线**：2011 年至今，每个交易日 241 根，从 `09:30` 开盘集合竞价到 `15:00` 收盘；
- **每日更新**：每个交易日收盘后追加当天数据，已归档的历史文件不再改动；
- **逐文件校验**：根目录 `manifest.json` 记录每个文件的大小、行数、日期范围和 SHA256；
- **按需下载**：全部拆成 48 MB 以内的小文件，按年、按月挑着下；
- **统一格式**：1 分钟线与日线表格列完全一致（8 列），Polars / DuckDB / pandas 直接读取；
- **AI 助手可直接同步**：配合夸克网盘官方 Skill 与本仓库的 [`sync_datahub.py`](sync_datahub.py)，只拉变化的文件并校验 SHA256。

文件数、容量和各表最新日期见上方「数据状态」与[数据集总览](https://insogao.github.io/a-stock-quark/datasets/)。

---

## 快速开始

### 只想先看看：下载 1 个日线文件

在网盘里进入 `stock/1d/`，下载 `2024.parquet`（全市场一整年日线，二十来 MB），`pip install pandas pyarrow` 后：

```python
import pandas as pd

df = pd.read_parquet("2024.parquet")
print(df[df["symbol"] == "600000.XSHG"].head())
```

### 让本地 AI 自动同步

把本仓库链接或 [使用方法.md](使用方法.md) 发给你的本地 AI（Claude Code / Codex / OpenCode 等），说一句：
> “按 `a-stock-quark` 的说明帮我同步行情数据到本地目录。”

完整步骤见网站的 [给 AI 助手](https://insogao.github.io/a-stock-quark/ai-agents.html)：

1. **准备环境**：`git clone https://github.com/insogao/a-stock-quark.git`；从 [`quark-clouddrive/quarkclouddrive_offical`](https://github.com/quark-clouddrive/quarkclouddrive_offical) 安装夸克网盘官方 Skill，执行 `login` 扫码授权，再用 `get-user-info` 确认；
2. **先选范围**：按任务挑路径前缀，例如只要日线 + 复权就选 `stock/1d/`、`stock/adj_factor/`、`reference/trade_calendar.parquet`；
3. **执行下载**：

   ```bash
   python sync_datahub.py \
     --cli "<path/to/quark-drive.cjs>" \
     --share-url "https://pan.quark.cn/s/751796d2385a?pwd=b9dp" \
     --local-dir "./a-stock-data" \
     --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet
   ```

   去掉所有 `--prefix` 即同步全部数据；日常更新重跑同一条命令，脚本只下载新增或变化的文件，并按 `manifest.json` 校验 SHA256（含单元测试 [`test_sync_datahub.py`](test_sync_datahub.py)）。

---

## 目录结构

```text
README.md                                   # 字段规范与口径说明
使用方法.md                                  # 给本地 AI 的同步入口指南
CHANGELOG.md                                # 变更记录
manifest.json                               # 文件清单：版本 / sha256 / 行数 / 日期范围 / 状态
stock/
  1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # 1 分钟线，每个月按体积拆成若干个 < 48 MB 的文件
  1d/<YYYY>.parquet                         # 日线，一年一份
  adj_factor/<YYYY>.parquet                 # 复权因子（除权除息事件），一年一份
index/
  1d/<code>.parquet                         # 宽基指数日线，一个指数一份
  1m/<code>/<YYYY>.parquet                  # 宽基指数 1 分钟线，一个指数一年一份
reference/
  trade_calendar.parquet                    # 交易日历
  securities_master.parquet                 # 证券主表（含退市）
  name_history.parquet                      # 简称变更
  st_history.parquet                        # ST / *ST 区间
  price_limits/<YYYY>.parquet               # 涨跌停价
  share_capital.parquet                     # 股本变更事件（按公告时点取数）
  share_capital_daily/<YYYY>.parquet        # 每日股本与市值
  bse_code_map.parquet                      # 北交所旧代码映射
  suspensions.parquet                       # 停牌日（2026-10 起）
  stock_1m_gaps_2026-10_to_2026-12.parquet  # 1 分钟线缺口分类（2026-10 起）
  sw_member_2014.parquet                    # 申万行业 2014 版
  sw_member_2021.parquet                    # 申万行业 2021 版
  chip_distribution_daily/<YYYY>.parquet    # 筹码分布
  share_unlock_schedule/<YYYY>.parquet      # 限售解禁（含已公告的未来计划）
  shareholder_trades.parquet                # 股东增减持
```

各表的行数、日期范围与分年覆盖见[数据集总览](https://insogao.github.io/a-stock-quark/datasets/)，每天随清单自动更新。

- 月末收口与往年的文件在清单里标为 `sealed`（已归档，内容固定）；当月分钟线、当年日线 / 复权因子 / 部分参考表标为 `open`（当期仍在追加）。

---

## 字段约定

### 行情：`stock/1m` 与 `stock/1d`（8 列，完全一致）

| 列 | 类型 | 单位 / 说明 |
|---|---|---|
| `ts` | int64 | 1 分钟线为 K 线**结束**时刻的 Unix 毫秒（UTC 时间轴，北京时间 = UTC+8）：`09:30` 为开盘集合竞价，`09:31` 覆盖 09:30:00–09:30:59，全天 241 根（至 `15:00`）；日线为当日 00:00 UTC |
| `symbol` | string | 6 位代码 + 交易所后缀，如 `600000.XSHG`、`000001.XSHE`、`920001.XBSE` |
| `open` / `high` / `low` / `close` | double | 元（不复权原始价） |
| `volume` | double | 股 |
| `amount` | double | 元 |

- 排序为 `(symbol, ts)`。
- 代码后缀：行情与参考表用 `.XSHG`（上交所）/ `.XSHE`（深交所）/ `.XBSE`（北交所）；`stock/adj_factor/` 用 `.SH` / `.SZ` / `.BJ`（映射 `.SH→.XSHG`、`.SZ→.XSHE`、`.BJ→.XBSE`，少量 `.NQ` 行不参与映射）；`index/1d/`、`index/1m/` 用 `.SH` / `.SZ` / `.CSI`。

### 指数

- `index/1d/<code>.parquet`：`date`(date32) + `open/high/low/close/volume/amount`，点位口径；`volume` 为股、`amount` 为元。
- `index/1m/<code>/<YYYY>.parquet`：与个股 1 分钟线同一套 8 列，`ts` 同样是 K 线结束时刻。

### 复权因子：`stock/adj_factor/<YYYY>.parquet`

`symbol`、`date`(date32)、`adj_factor`(double)，按除权除息事件记录：某只股票除权除息当天新增一行累计因子。

1. **读取全部年份**，按股票和日期向前匹配最近一次除权记录（backward asof）；`2011.parquet` 含 1900-01-01 的初始结转行，保证 2011 年起每天都能查到因子；从未除权的股票按 1.0。
2. **后复权价** = 原始价 × `adj_factor`（历史值固定）；**前复权价** = 原始价 × f(t) / f(锚定日)，每次新除权后整段重算。
3. 复权只作用于价格，成交量、成交额、换手率不乘因子。

```python
import polars as pl

px = (pl.read_parquet("stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))

# 读取全部年份的因子，并把 .SH/.SZ/.BJ 映射为 .XSHG/.XSHE/.XBSE
fac = (pl.read_parquet("stock/adj_factor/*.parquet")
         .filter(~pl.col("symbol").str.ends_with(".NQ"))
         .with_columns(pl.col("symbol")
                         .str.replace(r"\.SH$", ".XSHG")
                         .str.replace(r"\.SZ$", ".XSHE")
                         .str.replace(r"\.BJ$", ".XBSE"))
         .sort(["symbol", "date"]))

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward")
        .with_columns(pl.col("adj_factor").fill_null(1.0))
        .with_columns((pl.col("close") * pl.col("adj_factor")).alias("close_hfq")))
print(px.filter(pl.col("symbol") == "600000.XSHG").tail())
```

### 其他口径

- **停牌**：2026-09 及以前的全天停牌以 241 根零成交平盘 K 线表示；2026-10 起记录在 `reference/suspensions.parquet`，分钟线缺口分类见 `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`。
- **涨跌停**：用 `reference/price_limits/` 与 `limit_basis`（`official` 交易所公布 / `computed` 规则计算 / `none` 当日无限制）。
- **北交所**：`920xxx.XBSE` 为现行代码，旧代码见 `reference/bse_code_map.parquet`；`pre_bse_cutoff_date` 之前属于原精选层 / 新三板阶段。
- **按公告时点取数**：带 `available_date` 的表用 `available_date <= t`，带 `ann_date` 的表用 `ann_date <= t`，回测只用到当时已公开的数据。
- **校验**：下载后先比 `size` 再比 `sha256`（对照 `manifest.json`）。

---

## 读取示例

```python
import polars as pl

# 一个月的 1 分钟线（每个月拆成若干个 part 文件）
m = pl.read_parquet("stock/1m/2024/2024-03.part-00.parquet")
bars = (m.filter(pl.col("symbol") == "600000.XSHG")
          .with_columns(pl.from_epoch("ts", time_unit="ms")
                          .dt.replace_time_zone("UTC")
                          .dt.convert_time_zone("Asia/Shanghai")
                          .alias("bar_end")))          # ts = K 线结束时刻

# 一整年 1 分钟线，按目录扫描
lf = pl.scan_parquet("stock/1m/2024/*.parquet").filter(pl.col("symbol") == "600000.XSHG")

# 参考表
susp = pl.read_parquet("reference/suspensions.parquet")
chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")
unlock = pl.scan_parquet("reference/share_unlock_schedule/*.parquet")
trades = pl.read_parquet("reference/shareholder_trades.parquet")
```

---

## 旧版 v1 链接

2026-12-15 前保存过旧版目录的用户：旧版链接 <https://pan.quark.cn/s/301a1f2a943f?pwd=BuuM> 的数据停在 2026-12-10，之后不再追加。请改用上面的新版链接重新同步，不要把新旧两套目录混在一起。

---

## 维护日志

完整变更记录见 [CHANGELOG.md](CHANGELOG.md)。数据问题请在 [Issues](https://github.com/insogao/a-stock-quark/issues) 反馈。

---

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！
