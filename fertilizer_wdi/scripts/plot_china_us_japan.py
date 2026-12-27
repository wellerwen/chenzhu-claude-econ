"""绘制中国、美国、日本的化肥使用强度对比图。"""
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

STYLES = {
    "CHN": ("中国", "#A2303D", "-", "o"),
    "USA": ("美国", "#14678A", "--", "s"),
    "JPN": ("日本", "#815200", "-.", "D"),
}

series = {code: [] for code in STYLES}
with Path("data/processed/fertilizer_panel.csv").open(encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        code = row["iso3"]
        if code in series:
            raw_value = row["fertilizer_kg_per_ha"]
            series[code].append((int(row["year"]), float(raw_value) if raw_value else math.nan))

plt.rcParams["font.family"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
figure, axis = plt.subplots(figsize=(11, 6), facecolor="white", layout="constrained")
for code, (name, color, line_style, marker) in STYLES.items():
    years, values = zip(*sorted(series[code]))
    axis.plot(years, values, color=color, linestyle=line_style, linewidth=2.5)
    last_year, last_value = next((y, v) for y, v in reversed(list(zip(years, values)))
                                 if math.isfinite(v))
    axis.scatter(last_year, last_value, color=color, marker=marker, s=35, zorder=4)
    offset = {"CHN": 0, "USA": 13, "JPN": -13}[code]
    axis.annotate(f"{name}  {last_value:.1f}", xy=(last_year, last_value),
                  xytext=(12, offset), textcoords="offset points", color=color,
                  fontsize=11, fontweight="bold", va="center",
                  arrowprops={"arrowstyle": "-", "color": color, "lw": 0.8})

axis.set(xlim=(1980, 2031), ylim=(0, 535), ylabel="千克／公顷耕地",
         xticks=[1980, 1990, 2000, 2010, 2020, 2024])
axis.set_title("中美日化肥使用强度对比", loc="left", fontsize=19, pad=15)
axis.set_xlabel("年份  ·  末端标注为 2024 年观测值  ·  来源：世界银行 WDI", loc="left")
axis.grid(axis="y", color="#DDD", linewidth=0.8)
axis.spines[["top", "right"]].set_visible(False)
figure.savefig("output/fertilizer_china_us_japan.png", dpi=180)
