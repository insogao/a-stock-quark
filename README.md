# a-stock-quark

<!-- DATA_STATUS_START -->
![数据更新](https://img.shields.io/badge/数据更新至-2026--12--10-brightgreen)

### 数据状态
| 指标 | 当前值 |
|---|---|
| 最新交易日 | `2026-12-10` |
| Manifest 版本 | `v2.20261212.192114` |
| 文件总数 / 总容量 | 1240 个数据文件（41.07 GB） |
| 最后更新时间（北京时间） | `2026-12-12T19:21:14+08:00` |
<!-- DATA_STATUS_END -->

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！

> **A 股全市场（含退市）2011 至今 1 分钟 / 日线 Parquet 行情库 · 夸克网盘公开共享 · AI 原生自动增量同步**

专为本地 AI 编程助手（Claude Code / Codex / Antigravity / OpenCode / WorkBuddy 等）与量化研究设计：
- **一次全量，每日增量**：2011–2026-09 历史存量原样打包，2026-10 起增量按 `< 48 MB` 滚动块持续更新；
- **严格 Schema 统一**：历史与增量共享同一套 Arrow Schema，Polars / DuckDB 直接 `**/*.parquet` 无缝扫描；
- **AI 自动同步**：配合夸克网盘官方 Skill，本地 AI 自动探测更新、仅拉取变更块并完成 SHA256 校验。

---

## 夸克网盘分享链接

- **分享地址**：https://pan.quark.cn/s/301a1f2a943f
- **提取码**：`BuuM`
- **更新频率**：交易日 17:00 后自动增量更新（详见 [CHANGELOG.md](CHANGELOG.md)）

---

## 快速开始（直接发给你的本地 AI）

把本仓库链接或网盘根目录下的 [使用方法.md](使用方法.md) 发给你的本地 AI，说一句：
> “按 `a-stock-quark` 的说明帮我安装夸克网盘 Skill、登录并同步行情数据到我的本地目录。”

### 本地 AI 同步流程
1. **安装官方 Skill 并登录**：从 [`quark-clouddrive/quarkclouddrive_offical`](https://github.com/quark-clouddrive/quarkclouddrive_offical) 安装夸克网盘 Skill，执行 `login` 引导用户扫码授权。
2. **首次下载**：
   - `stock/*/history/`（2011–2026-09，1m 单文件 1.4–4.1 GB）：因夸克 CLI 单文件自动下载上限为 50 MB，请用户在夸克客户端/网页端**仅首次手动下载一次**；
   - `stock/*/daily/`（2026-10 起）及 `reference/`：全部文件均严格 **`< 50 MB`**，由本地 AI 自动拉取。
3. **每日增量检查**：
   - 调用 `share-detail` 检查分享根目录 `manifest.json` 的 `(fid, size, updated_at)`；无变化则直接结束；
   - 有变化时先 `--overwrite` 下载最新 `manifest.json`（唯一真值索引）；
   - 已 `sealed` 且本地 `sha256` 一致的块永久跳过；仅下载新增或 `open` 活跃块变更文件，并按 `manifest.json` 校验 `sha256`（不一致时等待 1–2 分钟重试）。
   - 本仓库也提供开箱即用的增量同步脚本 [`sync_datahub.py`](sync_datahub.py)（含单元测试 [`test_sync_datahub.py`](test_sync_datahub.py)），可直接运行：
     ```bash
     python sync_datahub.py \
       --cli "<path/to/quark-drive.cjs>" \
       --share-url "https://pan.quark.cn/s/301a1f2a943f" \
       --passcode "BuuM" \
       --local-dir "./a-stock-data"
     ```

---

## 数据覆盖与目录结构

```text
A股全周期数据每日更新/
  README.md                                   # 详细字段规范与已知口径说明
  使用方法.md                                  # 给本地 AI 的同步入口指南
  CHANGELOG.md                                # 每日/版本更新记录
  manifest.json                               # 全量文件清单（version / sha256 / rows / dates / state）
  stock/
    1m/
      history/                                # 2011..2025.parquet, 2026-01..2026-09.parquet（原样）
      daily/YYYY/YYYY-MM.part-NN.parquet      # 2026-10 起月内滚动 <48 MB 块（open / sealed）
    1d/
      history/                                # 2011..2026-09.parquet（原样）
      daily/YYYY.parquet                      # 2026-10 起按年追加（<48 MB，超限滚至 .part-01）
    adj_factor/
      history/all.parquet                     # 事件式后复权因子（1900-01-01 ~ 2026-10-30）
  reference/                                  # 10 张参考表 / 40 个文件（字段说明见 reference/README.md）
    trade_calendar.parquet                    # 交易日历（date, is_open）
    securities_master.parquet                 # 证券主表（上市日/退市日/板块/名称）
    name_history.parquet                      # 名称变更历史
    st_history.parquet                        # ST 区间（basis=rename_record/daily_list/inferred）
    price_limits/YYYY.parquet                 # 涨跌停价（18 列，limit_basis=official/computed/none）
    share_capital.parquet                     # 股本变动事件（PIT，basis=event）
    share_capital_daily/YYYY.parquet          # 每日股本与市值快照（股 / 元）
    bse_code_map.parquet                      # 老代码 → 920xxx 对照（pair_basis）
    suspensions.parquet                       # 增量期停牌表（symbol, date, basis）
    stock_1m_gaps_*.parquet                   # 增量期缺口分类表（区分停牌/新股首日与真实缺口）
```

### 字段约定与 Schema
- **`stock_1m/v1`**（ZSTD level 3，按 `(symbol, ts)` 升序）：
  `ts: int64`（bar 时间戳，UTC epoch 毫秒；北京时间 09:30 = 01:30 UTC，转换时请加 8 小时）、`symbol: string`（`000001.XSHE` / `600519.XSHG` / `830799.XBSE`）、`open/high/low/close: double`（元，**不复权原始价**）、`volume: double`（**股**）、`amount: double`（**元**）、`source: string`、`ingested_at: int64`。
- **`stock_1d/v1`**：同上（无 `ingested_at`，`ts` 为交易日 `00:00 UTC`）。
- **`adj_factor/v1`**：`symbol: string`、`d: date32[day]`、`hfq_factor: double`（事件式后复权因子，按 symbol forward-fill 使用）。

---

## 读取示例

```python
import polars as pl

# 全量扫描 2011 至今 1 分钟线 / 日线（自动合并 history 与 daily）
lf_1m = pl.scan_parquet("stock/1m/**/*.parquet")
lf_1d = pl.scan_parquet("stock/1d/**/*.parquet")

# 复权因子与增量期停牌表
adj = pl.read_parquet("stock/adj_factor/history/all.parquet")
susp = pl.read_parquet("reference/suspensions.parquet")
```

---

## 已知口径说明
- **停牌表示差异**：2011–2026-09 历史 1m 对全天停牌股填充 241 根零成交平盘 bar；2026-10 起增量不伪造停牌 bar，改由 `reference/suspensions.parquet` 显式标注。
- **北交所（`.XBSE`）**：增量成交量手→股（`×100`）换算已核验通过；原 `83xxxx`/`43xxxx` 旧代码已迁移至 `920xxx`，跨旧新代码拼接需配合代码映射表（计划补充至 `reference/`）。
- **日线与 1m 核对口径**：1m 首根 `09:30` bar 已包含 `09:25` 集合竞价（开盘价与交易所日线一致率 98.0%）；1m 汇总成交量与交易所日线中位相对差 0.002%（99.86% 在 2% 内），极小尾差来自零股及科创板盘后固定价格交易。
- **复权因子**：当前历史复权因子覆盖至 `2026-10-30`，后续复权因子核验完成后补充至 `stock/adj_factor/daily/`。

---

## 维护日志

完整变更记录见 [CHANGELOG.md](CHANGELOG.md)。

---

> 本项目完全免费、每日更新，如果对你有帮助，请点个 ⭐ **Star** 支持和鼓励我们持续维护！
