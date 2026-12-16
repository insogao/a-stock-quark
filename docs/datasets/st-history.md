<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/st-history.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/st-history.md
> 数据更新至: 2026-12-15 · 页面生成于: 2026-12-16 · 数据版本: v2.20261216.180719

[首页](../index.html) / [数据集](index.html) / ST 状态区间

reference/st_history.parquet

# ST 状态区间

ST 状态区间：覆盖 1998-04-28 至 2026-12-09，共 1 个文件、2,843 行、45.1 KB，批量更新，免费下载，无需注册。

`reference/st_history.parquet` 给出 2,843 段 ST / *ST 状态区间，覆盖 1998-04-28 至 2026-12-09。每段包含 `st_type`、起止日期、公告日、变更原因和区间依据；`st_days_exchange_list` 是该区间在交易所名单中的天数，可直接用来核对区间完整性。

- **文件**: 1
- **行数**: 2,843
- **容量**: 45.1 KB
- **时间范围**: 1998-04-28 .. 2026-12-09
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/751796d2385a?pwd=b9dp)

链接已含提取码 b9dp，点开自动填入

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

## 读取示例

```python
import polars as pl

st = pl.read_parquet("reference/st_history.parquet")
one = st.filter(pl.col("symbol") == "600234.XSHG").sort("start_date")
print(one)
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/st_history.parquet` | 2,843 | 45.1 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
