<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/sw-member-2014.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/sw-member-2014.md
> 数据更新至: 2026-12-18 · 页面生成于: 2026-12-21 · 数据版本: v2.20261221.170352

[首页](../index.html) / [数据集](index.html) / 申万行业归属 2014 版

reference/sw_member_2014.parquet

# 申万行业归属 2014 版

申万行业归属 2014 版：覆盖 1990-12-10 至 2021-12-13，共 1 个文件、6,175 行、74.4 KB，历史版本（2021-12 起由 2021 版接替），免费下载，无需注册。

`reference/sw_member_2014.parquet` 是申万 2014 版行业归属表，6,175 行，包含一级到三级行业代码与名称、`in_date` / `out_date` 和 `sw_version`，覆盖 2014 版有效期内每只股票的行业归属历史。2021-12-13 起请配合 2021 版使用。

- **文件**: 1
- **行数**: 6,175
- **容量**: 74.4 KB
- **时间范围**: 1990-12-10 .. 2021-12-13
- **更新频率**: 历史版本（2021-12 起由 2021 版接替）
- **文件状态**: 1 已归档

按 `in_date` .. `out_date` 统计

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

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

## 读取示例

```python
import polars as pl

sw = pl.read_parquet("reference/sw_member_2014.parquet")
one = sw.filter(pl.col("symbol") == "600000.XSHG").sort("in_date")
print(one)
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/sw_member_2014.parquet` | 6,175 | 74.4 KB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
