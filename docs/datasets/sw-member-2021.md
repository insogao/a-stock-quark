<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/sw-member-2021.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/sw-member-2021.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / 申万行业归属 2021 版

reference/sw_member_2021.parquet

# 申万行业归属 2021 版

申万行业归属 2021 版：`reference/sw_member_2021.parquet`，覆盖 1986-12-20 至 2026-11-12，共 1 个文件、7,766 行、90.4 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/sw_member_2021.parquet` 是申万 2021 版行业归属表，7,766 行，列结构与 2014 版一致：一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`。2021 版自 2021-12-13 起生效，新增或拆分的行业会以更晚的 `in_date` 出现。

- **文件**: **1**
- **行数**: **7,766**
- **容量**: **90.4 KB**
- **时间范围**: **1986-12-20 .. 2026-11-12**
- **文件状态**: **1 sealed / 0 open**

`in_date` .. `out_date` 口径

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `l1_code` | `string` | — | 一级行业代码 |
| `l1_name` | `string` | — | 一级行业名称 |
| `l2_code` | `string` | — | 二级行业代码 |
| `l2_name` | `string` | — | 二级行业名称 |
| `l3_code` | `string` | — | 三级行业代码 |
| `l3_name` | `string` | — | 三级行业名称 |
| `in_date` | `date32` | 日期 | 纳入日期 |
| `out_date` | `date32` | 日期 | 移出日期（右端包含） |
| `sw_version` | `string` | — | 分类版本 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/sw_member_2021.parquet` | 7,766 | 90.4 KB | sealed |

## 已知口径与注意事项

- 2021 版与 2014 版是两套分类，**不要拼接**；2014 版有效期约到 2021-12-10，2021 版从 2021-12-13 起。
- `out_date` 为右端包含；为空表示仍属该行业。
- 2021 年后新设行业的历史归属不会倒推到 2021 年以前，早期区间的行业覆盖会比 2014 版稀。
- 行业分类会持续修订，历史归属以表内区间为准。

## 读取示例

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2021.parquet")
one = sw.filter(pl.col("symbol") == "000001.XSHE").sort("in_date")
print(one)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
