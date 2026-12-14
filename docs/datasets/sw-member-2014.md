<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/sw-member-2014.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/sw-member-2014.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / 申万行业归属 2014 版

reference/sw_member_2014.parquet

# 申万行业归属 2014 版

申万行业归属 2014 版：`reference/sw_member_2014.parquet`，覆盖 1990-12-10 至 2021-12-13，共 1 个文件、6,175 行、74.4 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），已冻结更新。

`reference/sw_member_2014.parquet` 是申万 2014 版行业归属表，6,175 行，包含一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`。它覆盖 1990-12-10 至 2021-12-13 的历史归属，`out_date` 为空表示当前仍属该行业。

- **文件**: **1**
- **行数**: **6,175**
- **容量**: **74.4 KB**
- **时间范围**: **1990-12-10 .. 2021-12-13**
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
| `reference/sw_member_2014.parquet` | 6,175 | 74.4 KB | sealed |

## 已知口径与注意事项

- 2014 版与 2021 版是两套分类，**不要拼接**；按日期选择其中一版使用。
- `out_date` 为右端包含；为空表示仍属该行业。
- 一只股票在同一日期只应有一个三级行业；跨行业变更会表现为多段区间。
- 行业分类本身会修订，历史归属以表内区间为准。

## 读取示例

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2014.parquet")
one = sw.filter(pl.col("symbol") == "600000.XSHG").sort("in_date")
print(one)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
