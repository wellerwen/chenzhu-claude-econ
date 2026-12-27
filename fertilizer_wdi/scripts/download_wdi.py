"""下载 WDI 原始响应。运行时以练习项目为当前目录。"""
import argparse
import json
from pathlib import Path
from urllib.request import urlopen

COUNTRIES = {
    "USA": "美国", "CAN": "加拿大", "GBR": "英国", "DEU": "德国",
    "FRA": "法国", "ITA": "意大利", "ESP": "西班牙", "NLD": "荷兰",
    "CHE": "瑞士", "SWE": "瑞典", "JPN": "日本", "CHN": "中国",
    "IND": "印度", "BRA": "巴西",
}
INDICATOR = "AG.CON.FERT.ZS"
START, END = 1980, 2025
ROOT = "https://api.worldbank.org/v2/country"


def download(countries, years, path):
    url = f"{ROOT}/{countries}/indicator/{INDICATOR}?date={years}&source=2&format=json&per_page=1000"
    with urlopen(url, timeout=60) as response:
        body = response.read()
    header, rows = json.loads(body)
    if header["pages"] != 1 or header["total"] != len(rows):
        raise ValueError(f"WDI 响应不完整：{url}")
    with path.open("xb") as file:
        file.write(body)
    print(f"{url}\n{path} | {len(rows)} rows | WDI {header['lastupdated']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", help="快照标签，例如 2026-12-26")
    args = parser.parse_args()
    download(";".join(COUNTRIES), f"{START}:{END}",
             Path("rawdata") / f"wdi_fertilizer_{args.snapshot}.json")
    download("CHN", "2024", Path("rawdata") / f"wdi_china_2024_{args.snapshot}.json")
