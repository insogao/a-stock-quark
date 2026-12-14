# a-stock-quark

<!-- DATA_STATUS_START -->
![数据更新](https://img.shields.io/badge/数据更新至-2026--12--14-brightgreen)

### 数据状态
| 指标 | 当前值 |
|---|---|
| 最新交易日 | `2026-12-14` |
| Manifest 版本 | `v2.20261214.220511` |
| 文件总数 / 总容量 | 1358 个数据文件（41.41 GB） |
| 最后更新时间（北京时间） | `2026-12-14T22:05:11+08:00` |
<!-- DATA_STATUS_END -->

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！

> **A 股全市场（含退市）2011 至今 1 分钟 / 日线 Parquet 行情库 · 夸克网盘公开共享 · AI 原生自动增量同步**

> **网站（浏览器直接看，无需下载）**：[https://insogao.github.io/a-stock-quark/](https://insogao.github.io/a-stock-quark/) — 数据集索引、字段与单位、分年覆盖、校验结果与常见问题；英文版在 `/en/`。

专为本地 AI 编程助手（Claude Code / Codex / Antigravity / OpenCode / WorkBuddy 等）与量化研究设计：
- **v2 发布树（2026-12-15 起唯一更新）**：分钟线按月分片、日线按年一份、复权因子按年一份，全树 **1,275 个文件 / 41.17 GB**；
- **全树都能自动下载**：所有文件都 `< 48 MB`（最大 46.1 MB），首次全量也不必手动搬大文件；
- **严格 Schema 统一**：1m / 1d 共用同一套 8 列 Arrow Schema，Polars / DuckDB 直接 `**/*.parquet` 无缝扫描；
- **AI 自动同步**：配合夸克网盘官方 Skill，本地 AI 自动探测更新、仅拉取变更文件并完成 SHA256 校验。

---

## 版本切换：v1 → v2（2026-12-15 生效）

| | **新版 v2（唯一更新）** | 旧版 v1（已冻结） |
|---|---|---|
| 分享链接 | https://pan.quark.cn/s/751796d2385a | https://pan.quark.cn/s/301a1f2a943f |
| 提取码 | `b9dp` | `BuuM` |
| 覆盖 | 1,275 个文件 / 41.17 GB | 数据停在 `2026-12-10` |
| 目录结构 | `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet`、`stock/1d/<YYYY>.parquet`、`stock/adj_factor/<YYYY>.parquet`、`index/1d/<code>.parquet`、`reference/` | `stock/*/history/` + `stock/*/daily/` |
| 增量 | 每个交易日收盘后追加 | **不再追加**，仅保历史可下载 |

2026-12-15 起所有新数据只写入 v2 树；v1 保持可下载但不会再新增一个交易日。

---

## 夸克网盘分享链接

- **分享地址**：https://pan.quark.cn/s/751796d2385a
- **提取码**：`b9dp`
- **数据网站**：https://insogao.github.io/a-stock-quark/ （数据集说明、字段口径、覆盖与校验结果，随清单重新生成）
- **更新频率**：交易日 17:00 后自动增量更新（详见 [CHANGELOG.md](CHANGELOG.md)）
- **校验索引**：网盘根目录的 `manifest.json` 是唯一真值（每文件的 `sha256` / `rows` / `min_date` / `max_date` / `state`）

---

## 快速开始（直接发给你的本地 AI）

把本仓库链接或网盘根目录下的 [使用方法.md](使用方法.md) 发给你的本地 AI，说一句：
> “按 `a-stock-quark` 的说明帮我安装夸克网盘 Skill、登录并同步行情数据到我的本地目录。”

### 本地 AI 同步流程
1. **安装官方 Skill 并登录**：从 [`quark-clouddrive/quarkclouddrive_offical`](https://github.com/quark-clouddrive/quarkclouddrive_offical) 安装夸克网盘 Skill，执行 `login` 引导用户扫码授权。
2. **首次全量下载**：v2 全树没有大文件，单文件最大 46.1 MB、严格 `< 48 MB`，因此**首次也可以全自动拉取**，不再需要手动搬运 1.4–4.1 GB 的历史大包（v1 才需要）。
3. **每日增量检查**：
   - 调用 `share-detail` 检查分享根目录 `manifest.json` 的 `(fid, size, updated_at)`；无变化则直接结束；
   - 有变化时先 `--overwrite` 下载最新 `manifest.json`；
   - 已 `sealed` 且本地 `sha256` 一致的块永久跳过；只下载新增或 `open` 状态变更的文件，并按 `manifest.json` 校验 `sha256`（不一致时等待 1–2 分钟重试）。
4. **开箱即用的同步脚本**：本仓库提供 [`sync_datahub.py`](sync_datahub.py)（含单元测试 [`test_sync_datahub.py`](test_sync_datahub.py)）：
   ```bash
   python sync_datahub.py \
     --cli "<path/to/quark-drive.cjs>" \
     --share-url "https://pan.quark.cn/s/751796d2385a" \
     --passcode "b9dp" \
     --local-dir "./a-stock-data"
   ```

---

## 数据覆盖与目录结构（v2）

```text
quant_data_v2/
  README.md                                   # 详细字段规范与已知口径说明
  使用方法.md                                  # 给本地 AI 的同步入口指南
  CHANGELOG.md                                # 变更记录（只写数据口径与结构变化）
  manifest.json                               # 全量清单：version / sha256 / rows / 日期范围 / state
  stock/
    1m/<YYYY>/<YYYY-MM>.part-NN.parquet       # 分钟线，按月分片，每片 < 48 MB
    1d/<YYYY>.parquet                         # 日线，一年一份
    adj_factor/<YYYY>.parquet                 # 复权因子变更事件，一年一份
  index/1d/<code>.parquet                     # 9 个宽基指数日线
  reference/                                  # 参考表（主表、日历、停牌、涨跌停、股本、行业、筹码、解禁、增减持等）
    trade_calendar.parquet
    securities_master.parquet
    name_history.parquet
    st_history.parquet
    price_limits/<YYYY>.parquet
    share_capital.parquet
    share_capital_daily/<YYYY>.parquet
    bse_code_map.parquet
    suspensions.parquet
    stock_1m_gaps_2026-10_to_2026-12.parquet
    sw_member_2014.parquet
    sw_member_2021.parquet
    chip_distribution_daily/<YYYY>.parquet     # 2026-12-14 新增
    share_unlock_schedule/<YYYY>.parquet       # 2026-12-14 新增
    shareholder_trades.parquet                 # 2026-12-14 新增
```

**分片规则**
- 分钟线按年月分片，每片 `< 48 MB`（当前最大 46.1 MB）；一个交易日的分钟线不会跨片，除非该日单独 ≥ 48 MB（此时按代码段切分）。
- 日线、复权因子都是一年一份；参考表中带年份的表同样按年分片。
- 月末收口的分片标 `sealed`，永不修改；当期仍在追加或重写的文件标 `open`（当月分钟线分片、当年日线、当年复权因子、当年参考表 `price_limits` / `share_capital_daily` / `chip_distribution_daily`、当年指数分钟线）。

---

## 字段约定与 Schema（v2）

### 行情：`stock/1m` 与 `stock/1d`（8 列，完全一致）

| 列 | 类型 | 单位 / 说明 |
|---|---|---|
| `ts` | int64 | bar 起始时刻，Unix 毫秒（UTC 时间轴，中国时区 +8） |
| `symbol` | string | 6 位代码 + 交易所后缀，如 `600000.XSHG`、`000001.XSHE`、`920001.XBSE` |
| `open` / `high` / `low` / `close` | double | 元（**不复权原始价**） |
| `volume` | double | **股**（原始手数 ×100 已换算；北交所同样 ×100） |
| `amount` | double | **元** |

- 排序为 `(symbol, ts)`；**没有** `source`、`ingested_at` 列（v1 才有）。
- 股票代码后缀统一为 `.XSHG`（上交所）/ `.XSHE`（深交所）/ `.XBSE`（北交所），与 v1 相同；两处例外：`stock/adj_factor/` 沿用 `.SH` / `.SZ` / `.BJ` / `.NQ`（对齐前映射 `.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，`.NQ` 丢弃），`index/1d/`、`index/1m/` 指数文件/代码用 `.SH` / `.SZ` / `.CSI`。
- 未映射到交易所的新三板老码记 `.NQ`，不在股票池内。

### 指数：`index/1d/<code>.parquet`

`date`(date32) + `open/high/low/close/volume/amount`，`volume` 为**股**、`amount` 为**元**，与个股口径一致。

### 复权因子：`stock/adj_factor/<YYYY>.parquet`

`symbol`(string)、`date`(date32)、`adj_factor`(double)，是**变更事件表**：只在某只股票发生除权除息的交易日新增一行，**不是**日频表。

`symbol` 后缀沿用 `.SH` / `.SZ` / `.BJ` / `.NQ`（如 `600000.SH`），与行情表的 `.XSHG` / `.XSHE` / `.XBSE` 不同；对齐前先映射，`.NQ` 无 v2 对应直接丢弃：

```python
SUFFIX = {"SH": "XSHG", "SZ": "XSHE", "BJ": "XBSE"}
def to_v2_symbol(symbol: str) -> str | None:
    code, suf = symbol.rsplit(".", 1)
    return f"{code}.{SUFFIX[suf]}" if suf in SUFFIX else None  # .NQ dropped
```

---

## 复权因子使用规则

1. **先 asof 再算价。** 取某日因子必须按 `(symbol, date)` 做向后 asof 并前向填充到日频面板，再与日线对齐；中间没有新行的日期沿用最近一次变更值，不要线性插值。
2. **累计因子，两种复权都只用比值：**
   - **后复权价** = 原始价 × `adj_factor`（等价于 原始价 × f(t)/f(首日)，首日 = 1.0；历史值永不变化）；
   - **前复权价** = 原始价 × f(t)/f(最新)，`f(最新)` 取你锚定的展示日。新的一次除权会抬高最新因子，所以**前复权序列每次除权后都要整段重算**，不能增量拼接。
3. **复权只作用于价格。** 成交量、成交额、换手率等比值类指标不乘因子。
4. **变更日即除权除息日。** 当日价格已是除权后价格；做「前一交易日收盘 × 旧因子」这类计算时，要按当日是否发生变更切换因子。
5. **不要拿因子绝对值做横向比对。** 本表因子与外部商业数据源的原始水平相差一个「每股恒定」的比例，这是预期的；复权收益只取决于比值，也不要用它推断市值或股本。
6. **覆盖与占位：** 因子只覆盖股票上市之后；`stock/adj_factor/2011.parquet` 额外携带每只股票 2010-12-31 之前的最后一行作为 carry-in（日期保留原值，多数是 `1900-01-01` 的 1.0 占位行），保证 2011 年起 asof 一定有值。从未除权的股票没有因子行，按 1.0 处理。

---

## 数据清单

时间范围优先取 `manifest.json` 的 `min_date` / `max_date`；该字段为空的表（`1d`、`adj_factor`、`index` 与多数单文件参考表）按文件内日期列统计，区间表在括号里注明所用列。

| 路径 | 时间范围 | 行数 | 说明 |
|---|---|---:|---|
| `stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet` | 2011-01-04 .. 2026-12-10 | 3,509,183,692 | 1 分钟 K 线；16 个年度目录 / 1,157 个分片，每片 < 48 MB |
| `stock/1d/<YYYY>.parquet` | 2011-01-04 .. 2026-12-10 | 14,371,980 | 日线；一年一份，共 16 个文件 |
| `stock/adj_factor/<YYYY>.parquet` | 1900-01-01 .. 2026-12-11 | 58,474 | 复权因子变更事件（非日频）；一年一份，共 16 个文件 |
| `reference/bse_code_map.parquet` | — | 337 | 北交所旧代码 → `920xxx` 映射：`old_code`、`old_code_alt`、`switch_date`、`pair_basis` 等 |
| `reference/chip_distribution_daily/<YYYY>.parquet` | 2018-01-02 .. 2026-12-11 | 9,716,691 | 筹码分布；2018–2026 共 9 个文件，一行 = 一只股票一个交易日 |
| `reference/name_history.parquet` | 2010-01-04 .. 2026-09-30（`first_seen` .. `last_seen`） | 9,611 | 证券简称变更：`symbol`、`name`、`first_seen`、`last_seen`、`boundary_uncertainty_days` |
| `reference/price_limits/<YYYY>.parquet` | 2011-01-04 .. 2026-12-10 | 14,371,980 | 涨跌停价；16 个文件，18 列，`limit_basis` = `official` / `computed` / `none` |
| `reference/securities_master.parquet` | 1990-12-10 .. 2026-12-08（`list_date`；`delist_date` 至 2026-12-11） | 5,957 | 证券主表：板块、上市日、退市日、首末 bar 日、`pre_bse_cutoff_date` 等 |
| `reference/share_capital.parquet` | 2008-12-25 .. 2026-09-30（`ann_date`） | 394,914 | 股本变更事件（PIT）：`ann_date`、`available_date`、`change_date`、`total_shares`、`float_shares` |
| `reference/share_capital_daily/<YYYY>.parquet` | 2011-01-04 .. 2026-12-10 | 14,173,764 | 每日股本与市值；16 个文件，股为股、市值为元 |
| `reference/share_unlock_schedule/<YYYY>.parquet` | 2010-01-04 .. 2034-01-20 | 5,372,532 | 限售解禁；按解禁日分年，25 个文件，一行 = 一条持有人明细 |
| `reference/shareholder_trades.parquet` | 2010-01-04 .. 2026-12-10 | 355,258 | 股东增减持；单文件，一行 = 一条公告明细 |
| `reference/st_history.parquet` | 1998-04-28 .. 2026-12-10（区间起点/终点） | 2,843 | ST/*ST 状态区间：`st_type`、`start_date`、`end_date`、`ann_date`、`interval_basis` |
| `reference/stock_1m_gaps_2026-10_to_2026-12.parquet` | 2026-10-08 .. 2026-12-07 | 492 | 增量期 1m 缺口分类：`bars`、`classification`、`basis`（区分停牌/新股首日与真实缺口） |
| `reference/suspensions.parquet` | 2026-10-08 .. 2026-12-04 | 228 | 停牌日表：`symbol`、`date`、`basis` |
| `reference/sw_member_2014.parquet` | `in_date` 1990-12-10 .. `out_date` 2021-12-13 | 6,175 | 申万 2014 版行业归属（`l1`~`l3` + `in_date` / `out_date`）；与 2021 版**不拼接** |
| `reference/sw_member_2021.parquet` | `in_date` 1986-12-20 .. `out_date` 2026-11-12 | 7,766 | 申万 2021 版行业归属；列同上，按日期选一版使用 |
| `reference/trade_calendar.parquet` | 1990-12-19 .. 2027-12-31 | 9,040 | 交易日历：`date`、`is_open`、`prev_open`、`next_open` |
| `index/1d/000001.SH.parquet` | 2005-01-04 .. 2026-12-11 | 5,329 | 上证指数日线 |
| `index/1d/000300.SH.parquet` | 2005-01-04 .. 2026-12-11 | 5,329 | 沪深 300 指数日线 |
| `index/1d/000688.SH.parquet` | 2020-01-02 .. 2026-12-11 | 1,682 | 科创 50 指数日线 |
| `index/1d/000852.SH.parquet` | 2005-01-04 .. 2026-12-11 | 5,329 | 中证 1000 指数日线 |
| `index/1d/000905.SH.parquet` | 2005-01-04 .. 2026-12-11 | 5,329 | 中证 500 指数日线 |
| `index/1d/399001.SZ.parquet` | 2005-01-04 .. 2026-12-11 | 5,329 | 深证成指日线 |
| `index/1d/399006.SZ.parquet` | 2010-06-01 .. 2026-12-11 | 4,015 | 创业板指日线 |
| `index/1d/399303.SZ.parquet` | 2010-01-04 .. 2026-12-11 | 4,113 | 国证 2000 指数日线 |
| `index/1d/932000.CSI.parquet` | 2015-01-05 .. 2026-12-11 | 2,901 | 中证 2000 指数日线 |

合计 **1,275 个文件 / 41.17 GB / 3,568,081,090 行**。

### 分年覆盖

| 年份 | 1m 分片数 | 1m 行数 | 1m 容量 (GB) | 1d 行数 | adj_factor 事件行数 |
|---|---:|---:|---:|---:|---:|
| 2011 | 34 | 129,294,572 | 1.33 | 517,695 | 7,824 |
| 2012 | 35 | 141,363,611 | 1.34 | 571,411 | 1,977 |
| 2013 | 40 | 141,627,988 | 1.50 | 569,588 | 1,958 |
| 2014 | 42 | 149,463,621 | 1.55 | 575,331 | 2,186 |
| 2015 | 52 | 143,967,616 | 1.85 | 578,398 | 2,508 |
| 2016 | 54 | 168,199,443 | 1.95 | 655,448 | 2,481 |
| 2017 | 58 | 192,577,316 | 2.10 | 757,061 | 3,091 |
| 2018 | 64 | 206,487,595 | 2.15 | 827,873 | 3,146 |
| 2019 | 68 | 214,196,944 | 2.41 | 897,282 | 3,060 |
| 2020 | 84 | 229,500,926 | 2.84 | 966,493 | 3,393 |
| 2021 | 85 | 258,914,253 | 3.12 | 1,086,890 | 3,837 |
| 2022 | 86 | 283,088,963 | 3.37 | 1,180,855 | 3,974 |
| 2023 | 100 | 306,752,994 | 3.51 | 1,273,852 | 4,036 |
| 2024 | 113 | 316,531,328 | 3.69 | 1,313,795 | 4,925 |
| 2025 | 125 | 321,744,640 | 3.91 | 1,333,385 | 5,074 |
| 2026 | 117 | 305,471,882 | 3.87 | 1,266,623 | 5,004 |
| **合计** | **1,157** | **3,509,183,692** | **40.50** | **14,371,980** | **58,474** |

2026 年数据截至 `2026-12-10`；复权因子已补齐到 `2026-12-11`。分年容量为两位小数四舍五入，合计按实际字节数计（40.50 GB）。

---

## 本次新增（2026-12-14）

三张参考表，单位一律沿用原始口径——价格/成本为**元**、股数为**股**、比率为**百分数**，不缩放、不补空值。它们没有迁移前版本，`manifest.json` 里 `verified_against_legacy = false`。

### 1. `reference/chip_distribution_daily/<YYYY>.parquet` — 筹码分布

- **范围**：`2018-01-02 .. 2026-12-11`，2018–2026 共 9 个文件，**9,716,691 行**。
- **列**：`symbol`、`date`、`his_low`、`his_high`、`cost_5pct` / `cost_15pct` / `cost_50pct` / `cost_85pct` / `cost_95pct`、`weight_avg`、`winner_rate`。
- **粒度**：一行 = 一只股票一个交易日；成本价为元，`winner_rate` 为百分数。
- **已知缺口**：**321 只代码没有对应的分布源行**，即这些股票在该表中完全没有记录（不是空值行）。做全市场对齐时要按需 `inner join`，或自行补齐并标注缺失。

### 2. `reference/share_unlock_schedule/<YYYY>.parquet` — 限售解禁

- **范围**：`2010-01-04 .. 2034-01-20`，按解禁日分年 25 个文件（2010–2034），**5,372,532 行**。
- **列**：`symbol`、`ann_date`、`unlock_date`、`unlock_shares`、`unlock_ratio`、`share_type`、`holder_name`。
- **粒度**：一行 = 一条持有人明细。同一解禁事件的 `unlock_shares` / `unlock_ratio` 会在该事件的每条持有人记录上重复，**取事件口径请按 `(symbol, unlock_date, unlock_shares, unlock_ratio, share_type)` 去重**。
- **保留的空值**：**462,811 行的 `ann_date` 为 null**，保留不插补；这些行无法做「公告日可见」过滤，按 `ann_date <= t` 做 PIT 时会被自然排除。
- **含未来计划**：2027 及以后的文件是公告计划口径，会随后续公告修订；回测取当日可见版本需按 `unlock_date >= t` 且 `ann_date <= t` 同时过滤。

### 3. `reference/shareholder_trades.parquet` — 股东增减持

- **范围**：`2010-01-04 .. 2026-12-10`，单文件，**355,258 行**。
- **列**：`symbol`、`ann_date`、`holder_name`、`holder_type`、`direction`（`increase` / `decrease`）、`change_shares`、`change_ratio`、`after_shares`、`after_ratio`、`avg_price`、`total_shares`。
- **粒度**：一行 = 一条公告明细；股数为股、价格为元、比率为百分数。

---

## 旧版 v1（冻结）

- **链接**：https://pan.quark.cn/s/301a1f2a943f ，提取码 `BuuM`（仍可下载）。
- **状态**：数据停在 **2026-12-10**，2026-12-15 起不再追加任何交易日，也不删除。
- **差异**：v1 仍是 `history/` + `daily/` 两层结构，schema 为 `stock_1m/v1`（多 `source`、`ingested_at` 列），复权因子是单个 `adj_factor/history/all.parquet`。
- **用法建议**：增量与新表一律取 v2。需要历史回溯时同一交易日在两棵树里的价格应逐值相等；发现不一致请先报数据问题，**不要自行合并两棵树**。

---

## 密封留出期规则（holdout）

- **`2026-10-01` 及以后的数据只用于留出评估**，不参与训练、调参、特征选择或任何形式的样本内拟合。
- 留出期数据照常发布，边界由使用者自己守：建模加载时按 `ts < 2026-10-01` 切片，评估时才放开。
- 相关参考表（筹码分布、解禁、增减持）同理：`date` / `unlock_date` / `ann_date` 落在 2026-10-01 及以后的行只用于留出评估。

---

## 读取示例

```python
import pyarrow.dataset as ds
import polars as pl

# 1 分钟线：按年目录扫描，或用过滤器只取一只股票
d = ds.dataset("quant_data_v2/stock/1m/2024", format="parquet")
tbl = d.to_table(filter=ds.field("symbol") == "600000.XSHG")

# 日线（ts -> 日期）与复权因子 asof 对齐
px = (pl.read_parquet("quant_data_v2/stock/1d/2024.parquet")
        .with_columns(pl.from_epoch("ts", time_unit="ms").dt.date().alias("date"))
        .sort(["symbol", "date"]))
fac = pl.read_parquet("quant_data_v2/stock/adj_factor/2024.parquet").sort(["symbol", "date"])
px = px.join_asof(fac, on="date", by="symbol", strategy="backward")

# 后复权价（历史值永不变化）
px = px.with_columns((pl.col("close") * pl.col("adj_factor")).alias("hfq_close"))

# 参考表
susp = pl.read_parquet("quant_data_v2/reference/suspensions.parquet")
chip = pl.scan_parquet("quant_data_v2/reference/chip_distribution_daily/*.parquet")
unlock = pl.scan_parquet("quant_data_v2/reference/share_unlock_schedule/*.parquet")
trades = pl.read_parquet("quant_data_v2/reference/shareholder_trades.parquet")
```

---

## 已知口径说明

- **时间戳**：`ts` 为 bar 起始 Unix 毫秒（UTC 时间轴），北京时间 = UTC + 8；1m 首根 `09:30` bar 已包含 `09:25` 集合竞价。
- **单位归一**：`volume` 已按 手 → 股（×100）换算，`amount` 已按 千元 → 元（×1000）换算；北交所同样 ×100。指数成交量/额与个股口径一致。
- **停牌表示**：2011–2026-09 的 1m 对全天停牌股填充 241 根零成交平盘 bar（与旧树逐值一致）；2026-10 起不伪造停牌 bar，改由 `reference/suspensions.parquet`（`symbol`、`date`、`basis`）显式标注，缺口分类见 `stock_1m_gaps_2026-10_to_2026-12.parquet`。
- **涨跌停**：用 `reference/price_limits/` 与 `limit_basis`（`official` 交易所公布 / `computed` 规则计算 / `none` 当日无约束），不要从价格反推。
- **北交所**：`920xxx.XBSE` 为现行代码；旧 `83xxxx`/`43xxxx` 走 `reference/bse_code_map.parquet` 映射；`pre_bse_cutoff_date` 之前的行属于原精选层/新三板阶段，回测应按该列排除或单独处理。
- **日线与 1m 核对**：1m 首根开盘价与交易所日线一致率 98.0%；1m 汇总成交量与日线中位相对差 0.002%（99.86% 在 2% 内），极小尾差来自零股与盘后固定价格交易。
- **指数**：`index/1d` 为 9 个宽基指数的点位口径；深市指数的成交量/额是成分股口径，不等于全市场总量。
- **参考表 PIT**：凡带 `available_date` 的表，一律用 `available_date <= t` 取当日可用版本，不能用报告期或公告日近似；`ann_date` 与修订标记保留在表内，便于自行收紧口径。
- **校验**：`manifest.json` 是唯一可信来源，下载后先比 `size` 再比 `sha256`；`state` 为 `sealed` 的文件永不修改，`open` 的文件当日仍在追加。

---

## 维护日志

完整变更记录见 [CHANGELOG.md](CHANGELOG.md)。

---

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！
