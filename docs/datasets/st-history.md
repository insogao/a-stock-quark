<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/st-history.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/st-history.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / ST 状态区间

reference/st_history.parquet

# ST 状态区间

ST 状态区间：`reference/st_history.parquet`，覆盖 1998-04-28 至 2026-12-09，共 1 个文件、2,843 行、45.1 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/st_history.parquet` 给出 2,843 段 ST / *ST 状态区间，覆盖 1998-04-28 至 2026-12-10。每段包含 `st_type`、起止日期、公告日、名称变更原因和区间依据；`st_days_exchange_list` 是该区间在交易所名单中的天数，用于核对区间是否完整。

- **文件**: **1**
- **行数**: **2,843**
- **容量**: **45.1 KB**
- **时间范围**: **1998-04-28 .. 2026-12-09**
- **文件状态**: **1 sealed / 0 open**

状态区间起止

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `st_type` | `string` | — | `ST` / `*ST` |
| `start_date` | `date32` | 日期 | 区间开始 |
| `end_date` | `date32` | 日期 | 区间结束 |
| `start_uncertainty_days` | `int32` | 天 | 开始边界可能误差 |
| `end_uncertainty_days` | `int32` | 天 | 结束边界可能误差 |
| `ann_date` | `date32` | 日期 | 公告日 |
| `change_reason` | `string` | — | 变更原因 |
| `days_in_interval` | `int32` | 天 | 区间天数 |
| `st_days_exchange_list` | `int32` | 天 | 交易所名单天数 |
| `interval_basis` | `string` | — | 区间依据 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/st_history.parquet` | 2,843 | 45.1 KB | sealed |

## 已知口径与注意事项

- 区间可能与名称变更记录重叠或相邻；做逐日标记时要按日期判定，不要假设互斥。
- `ann_date` 是公告日，可能等于或早于生效日；`interval_basis` 说明区间来源。
- 交易所名单天数与区间天数不一致时，表内保留两列，便于自行选择口径。
- 本表不替代风险警示公告原文，极端情况下以公告为准。

## 读取示例

```python
import polars as pl

st = pl.read_parquet("reference/st_history.parquet")
one = st.filter(pl.col("symbol") == "600000.XSHG").sort("start_date")
print(one)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
