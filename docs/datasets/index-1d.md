<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/index-1d.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/index-1d.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 宽基指数日线（9 个指数）

index/1d/<code>.parquet

# 宽基指数日线（9 个指数）

宽基指数日线（9 个指数）：`index/1d/<code>.parquet`，覆盖 2005-01-04 至 2026-12-11，共 9 个文件、39,356 行、2.2 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`index/1d/` 提供 9 个宽基指数的日线，共 39,356 行：上证指数、沪深 300、科创 50、中证 1000、中证 500、深证成指、创业板指、国证 2000 与中证 2000。每个指数一个文件，文件名为指数代码加 `.SH` / `.SZ` / `.CSI` 后缀（与 `.XSHG` / `.XSHE` / `.XBSE` 的 1m/1d 行情和参考表不同，也与沿用 `.SH`/`.SZ`/`.BJ` 的 `stock/adj_factor` 不同，指数这里是第三种写法）。

- **文件**: **9**
- **行数**: **39,356**
- **容量**: **2.2 MB**
- **时间范围**: **2005-01-04 .. 2026-12-11**
- **文件状态**: **9 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `date` | `date32` | 日期 | 交易日 |
| `open` | `double` | 指数点 | 开盘点位 |
| `high` | `double` | 指数点 | 最高点位 |
| `low` | `double` | 指数点 | 最低点位 |
| `close` | `double` | 指数点 | 收盘点位 |
| `volume` | `double` | 股 | 成交量（股） |
| `amount` | `double` | 元 | 成交额（元） |

## 指数覆盖

| 数据集 | 数据集 | 行数 | 日期范围 | 文件状态 |
| --- | --- | --- | --- | --- |
| `000001.SH` | 上证指数 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000300.SH` | 沪深 300 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000688.SH` | 科创 50 | 1,682 | 2020-01-02 .. 2026-12-11 | sealed |
| `000852.SH` | 中证 1000 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `000905.SH` | 中证 500 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `399001.SZ` | 深证成指 | 5,329 | 2005-01-04 .. 2026-12-11 | sealed |
| `399006.SZ` | 创业板指 | 4,015 | 2010-06-01 .. 2026-12-11 | sealed |
| `399303.SZ` | 国证 2000 | 4,113 | 2010-01-04 .. 2026-12-11 | sealed |
| `932000.CSI` | 中证 2000 | 2,901 | 2015-01-05 .. 2026-12-11 | sealed |

## 已知口径与注意事项

- 指数为点位口径：`open/high/low/close` 是指数点，不是元。
- 深市指数的 `volume` / `amount` 是成分股口径，不等于全市场总量；不要用它统计全市场成交。
- 文件名后缀是 `.SH` / `.SZ` / `.CSI`，与 1m/1d 行情和参考表的 `.XSHG` / `.XSHE` / `.XBSE` 不同，也与 `stock/adj_factor` 的 `.SH` / `.SZ` / `.BJ` 不同。
- 各指数起始日期不同，短历史指数的行数明显更少。

## 读取示例

```python
import polars as pl

idx = pl.read_parquet("index/1d/000300.SH.parquet")
print(idx.tail(5))
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
