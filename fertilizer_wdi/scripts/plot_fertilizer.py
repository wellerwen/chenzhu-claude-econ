"""以共同纵轴绘制各国年度序列。"""
import csv
import math
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from download_wdi import COUNTRIES, END, START

with open("data/processed/fertilizer_panel.csv", encoding="utf-8-sig", newline="") as file:
    series = defaultdict(list)
    for row in csv.DictReader(file):
        value = row["fertilizer_kg_per_ha"]
        series[row["iso3"]].append((int(row["year"]), float(value) if value else math.nan))

plt.rcParams["font.family"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
figure, axes = plt.subplots(5, 3, figsize=(12, 12), sharex=True, sharey=True,
                            layout="constrained", facecolor="white")
maximum = max(value for points in series.values() for _, value in points if not math.isnan(value))
top = math.ceil(maximum / 200) * 200
for axis, (code, name) in zip(axes.flat, COUNTRIES.items()):
    years, values = zip(*series[code])
    axis.plot(years, values, color="#126782" if code != "CHN" else "#A63D40", linewidth=1.8)
    axis.set_title(name)
    axis.set(xlim=(START, END), ylim=(0, top), xticks=[1980, 1990, 2000, 2010, 2020])
    axis.grid(axis="y", color="#DDD", linewidth=0.6)
    axis.spines[["top", "right"]].set_visible(False)
    axis.tick_params(labelbottom=True, labelsize=8)
axes.flat[-1].set_visible(False)
figure.suptitle("14 国化肥使用强度（1980–2025）", fontsize=17)
figure.supxlabel("年份｜来源：世界银行 WDI")
figure.supylabel("化肥使用量（千克／公顷耕地）")
figure.savefig("output/fertilizer_python.png", dpi=180)
