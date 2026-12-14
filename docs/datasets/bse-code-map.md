<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/bse-code-map.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/bse-code-map.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / 北交所旧代码映射

reference/bse_code_map.parquet

# 北交所旧代码映射

北交所旧代码映射：`reference/bse_code_map.parquet`，共 1 个文件、337 行、12.8 KB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/bse_code_map.parquet` 提供 337 对北交所旧代码到现行 `920xxx` 代码的映射。每行给出旧代码与备选旧代码、旧 symbol、简称、切换日、`conflict` 标记和 `pair_basis`，用于把旧行情或旧持仓代码接到现行 `.XBSE` 代码上。

- **文件**: **1**
- **行数**: **337**
- **容量**: **12.8 KB**
- **时间范围**: **—（映射表）**
- **文件状态**: **1 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 现行 `920xxx.XBSE` |
| `bse_code` | `string` | — | 现行 6 位代码 |
| `old_code` | `string` | — | 旧代码 |
| `old_code_alt` | `string` | — | 备选旧代码 |
| `old_symbol` | `string` | — | 旧 symbol |
| `name` | `string` | — | 证券简称 |
| `switch_date` | `date32` | 日期 | 代码切换日 |
| `conflict` | `bool` | — | 是否存在冲突 |
| `pair_basis` | `string` | — | 配对依据 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/bse_code_map.parquet` | 337 | 12.8 KB | sealed |

## 已知口径与注意事项

- `switch_date` 可能为空：并非每一对都能确定切换日。
- `pair_basis` 标明配对依据，`conflict` 为真实冲突标记；冲突行不要直接用于回测。
- 映射只解决代码对应，不改变历史行情；旧代码阶段的行情仍按原代码存储。
- `pre_bse_cutoff_date` 在证券主表中，用于区分原精选层阶段。

## 读取示例

```python
import polars as pl

bse = pl.read_parquet("reference/bse_code_map.parquet")
print(bse.filter(pl.col("conflict")).head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
