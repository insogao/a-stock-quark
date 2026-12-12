# Changelog

- `2026-12-09` | **Initial Release (v20261209)**
  - Published unified A-share market data layout (`history/` 2011–2026-09 + `daily/` 2026-10–2026-12-07 rolling `< 48 MB` chunks).
  - `stock/1m/daily/2026/`: 23 rolling chunks (`2026-10.part-00..08`, `2026-11.part-00..10`, `2026-12.part-00..02`), all `< 48 MB`, 0 real gaps across 43 trading days × 5,582 A-shares.
  - `stock/1d/daily/2026.parquet`: yearly append covering 43 trading days (`2026-10-08`..`2026-12-07`, 4.30 MB).
  - Added `reference/suspensions.parquet` (228 full-day suspension records) and `reference/stock_1m_gaps_2026-10_to_2026-12.parquet`.
  - Verified BSE (`.XBSE`) volume unit conversion (`×100`, lots → shares) against 2026-09 history.
  - Added AI-native sync guide (`使用方法.md`) and automated daily 17:00 CST update schedule.
- `2026-12-09` | `v20261209.170047` | 75 files / 42.76 GB (2026-12-09 daily capture published)
- `2026-12-09` | `v20261209.191826` | 75 files / 42.76 GB
- `2026-12-09` | `v20261210.005332` | 76 files / 42.78 GB
- `2026-12-10` | `v20261210.192733` | 98 files / 42.93 GB
- `2026-12-10` | `v20261210.202221` | 98 files / 42.93 GB
- `2026-12-10` | `v20261210.204534` | 114 files / 43.11 GB
- `2026-12-10` | `v20261211.184244` | 116 files / 43.11 GB
- `2026-12-10` | `v2.20261212.192114` | 1240 files / 41.07 GB
