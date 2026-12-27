# 世界银行化肥使用强度（1980–2025）

比较 14 国每公顷耕地使用的化肥千克数。来源为 [世界银行 WDI](https://data.worldbank.org/indicator/AG.CON.FERT.ZS)，底层数据来自 FAO。

## 绘图前检查

- 完整性。按确认的 14 国和 46 年核对 644 个唯一键。将 WDI 单独调用的中国 2024 年值与面板核对。
- 合理性。指标定义为单位耕地面积上的化肥用量，非缺失值须为有限非负数。将末年覆盖与世界银行指标页的发布范围对照。

## 重跑

在本目录运行。已有原始响应时从第二行开始。新下载请使用新快照标签，保留已有原件。

```powershell
python scripts/download_wdi.py 2026-12-27
python scripts/build_panel.py 2026-12-27
python scripts/plot_fertilizer.py
$projectPath = (Get-Location).Path
$stataArguments = '/e do "{0}\scripts\plot_fertilizer.do" "{0}"' -f $projectPath
Start-Process -FilePath 'D:/Stata17/StataMP-64.exe' -ArgumentList $stataArguments -WorkingDirectory $projectPath -Wait -WindowStyle Hidden
```

两张图使用各国逐年原始观测、共同纵轴和中文标题。空值处断线。CSV 的肥料用量字段为空时表示 API 未提供数值。


## 结果

14 国在 1980–2024 年均有记录，2025 年全部缺失。中国 2024 年为 **393.265174716191 千克／公顷耕地**，与 WDI 单独 API 查询一致。荷兰从 1980 年的 803.3 降到 2024 年的 269.6，日本也长期下降。巴西和印度长期上升。中国在 2010 年代中期高位回落，2024 年和巴西的 397.1 相近。共同纵轴便于比较水平与大趋势，接近的数值可查面板 CSV。
