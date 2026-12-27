"""从原始快照生成面板、缺失报告和数据画像。"""
import argparse
import csv
import json
import math
from decimal import Decimal
from pathlib import Path

import pandas as pd

from download_wdi import COUNTRIES, END, INDICATOR, START

VALUE = "fertilizer_kg_per_ha"
YEARS = range(START, END + 1)


def read_snapshot(path):
    header, rows = json.loads(path.read_bytes(), parse_float=Decimal)
    if header["sourceid"] != "2" or header["total"] != len(rows):
        raise ValueError(f"WDI 来源或行数异常：{path}")
    values = {}
    for row in rows:
        key = row["countryiso3code"], int(row["date"])
        value = row["value"]
        if row["indicator"]["id"] != INDICATOR or key in values:
            raise ValueError(f"指标错误或键重复：{key}")
        if value is not None and (not math.isfinite(value) or value < 0):
            raise ValueError(f"非法指标值：{key} {value}")
        values[key] = value
    return header, values


def write_csv(path, columns, rows):
    with Path(path).open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)


def build(snapshot):
    header, source = read_snapshot(Path(f"rawdata/wdi_fertilizer_{snapshot}.json"))
    check_header, check = read_snapshot(Path(f"rawdata/wdi_china_2024_{snapshot}.json"))
    keys = [(country, year) for country in COUNTRIES for year in YEARS]
    if source.keys() - set(keys):
        raise ValueError("面板响应含范围外国家或年份")
    china_key = "CHN", 2024
    if check.keys() != {china_key} or check[china_key] != source.get(china_key):
        raise ValueError("中国 2024 年的单独 API 请求与面板不一致")
    if header["lastupdated"] != check_header["lastupdated"]:
        raise ValueError("两个 API 响应的版本日期不一致")

    panel = [(code, COUNTRIES[code], year, source.get((code, year))) for code, year in keys]
    write_csv("data/processed/fertilizer_panel.csv",
              ("iso3", "country", "year", VALUE), panel)
    # Stata 的 CSV 导入依赖 Java，另存 Unicode DTA 供作图。
    stata_data = Path("data/intermediate/fertilizer_panel.dta")
    stata_data.parent.mkdir(parents=True, exist_ok=True)
    pd.read_csv("data/processed/fertilizer_panel.csv").to_stata(
        stata_data, write_index=False, version=118
    )
    missing = []
    summary = []
    for code, name in COUNTRIES.items():
        absent = [year for year in YEARS if source.get((code, year)) is None]
        missing.extend((code, name, year) for year in absent)
        summary.append((code, name, len(YEARS) - len(absent), len(absent),
                        ", ".join(map(str, absent))))
    write_csv("output/missing_country_year.csv", ("iso3", "country", "year"), missing)
    write_csv("output/missing_by_country.csv",
              ("iso3", "country", "observed_count", "missing_count", "missing_years"), summary)

    total = len(panel)
    observed = total - len(missing)
    china = source.get(china_key)
    latest = max(year for _, _, year, value in panel if value is not None)
    matched = f"API {len(source)} 行 → 面板 {total} 行，按完整国家年份网格保留或补齐键，无删行。"
    profile = [
        "# 数据画像", "",
        f"- WDI 更新日期 {header['lastupdated']}。一行是一个国家的一年。",
        f"- 唯一键为 ISO3 与年份。总行数 {total}，唯一组合数 {len(set(keys))}。",
        "- ISO3、国家中文名和年份缺失率均为 0%。",
        f"- 指标非缺失 {observed} 行，缺失 {len(missing)} 行（{len(missing)/total:.2%}）。",
        f"- {matched}",
        f"- 样本最后有数据的年份为 {latest}。所有观测值均为有限非负数。",
        f"- 中国 2024 年为 {china} 千克/公顷，与同版本 WDI 单独查询一致。", "",
        "| 国家 | 非缺失 | 缺失 | 缺失年份 |", "|---|---:|---:|---|",
    ]
    profile.extend(f"| {name} | {n_obs} | {n_miss} | {years or '无'} |"
                   for _, name, n_obs, n_miss, years in summary)
    Path("DATA_PROFILE.md").write_text("\n".join(profile) + "\n", encoding="utf-8")
    print(matched)
    print(f"观测 {observed}，缺失 {len(missing)}，中国 2024 年 {china}，核对一致。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot")
    build(parser.parse_args().snapshot)

