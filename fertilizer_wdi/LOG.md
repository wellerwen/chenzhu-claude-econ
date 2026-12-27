# 运行日志

2026-12-27（本地时间，UTC+8）

- Python 3.14.6，Matplotlib 3.11.0。运行 `python scripts/download_wdi.py 2026-12-27`，主查询 644 行，中国 2024 年单独查询 1 行，两者的 WDI 更新日均为 2026-12-16。
- 运行 `python scripts/build_panel.py 2026-12-27`。原始主查询 644 行 → 面板 644 行。国家年份键唯一，无删行。保留 14 个空值，均为 2025 年。中国 2024 年原始 API 单独查询与面板均为 393.265174716191。
- 运行 `python scripts/plot_fertilizer.py`，生成 Python PNG。视图可区分荷兰、日本的长期下降和巴西、印度的长期上升。
- 使用 `git check-ignore rawdata/wdi_fertilizer_2026-12-27.json` 确认原始数据被忽略。

- Stata/MP 17.0。绝对 do-file 路径和项目根目录参数用于处理启动配置切换工作目录的问题。CSV 导入因 Java 缺失返回 r(5004)，改由 pandas 3.0.3 生成 DTA 中间文件，样本行数仍为 644。
- 按 README 中的 `Start-Process` 命令运行 `scripts/plot_fertilizer.do`，Stata 日志确认 644 行唯一键检查通过并成功导出 PNG。
- 运行 python scripts/plot_china_us_japan.py，同轴比较中国、美国和日本，生成 output/fertilizer_china_us_japan.png。三国各有 45 个非缺失值，2024 年末端标注分别为 393.3、127.8、111.0。
