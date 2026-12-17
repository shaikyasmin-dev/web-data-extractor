"""Download pages from https://www.scrapethissite.com (a site made for practice)."""
import time

import pandas as pd
import requests

from .clean import countries_frame, hockey_frame
from .parsers import last_page_number, parse_countries, parse_hockey

BASE = "https://www.scrapethissite.com/pages"
HEADERS = {"User-Agent": "Mozilla/5.0 (learning project)"}


def get(session, url, delay=1.0):
    resp = session.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    resp.encoding = 'utf-8'
    time.sleep(delay)
    return resp.text


def main(out="extracted_data.xlsx"):
    s = requests.Session()
    countries = parse_countries(get(s, f"{BASE}/simple/"))

    first = get(s, f"{BASE}/forms/?page_num=1")
    hockey = parse_hockey(first)
    for n in range(2, last_page_number(first) + 1):
        hockey += parse_hockey(get(s, f"{BASE}/forms/?page_num={n}"))

    with pd.ExcelWriter(out) as xl:
        countries_frame(countries).to_excel(xl, sheet_name="countries", index=False)
        hockey_frame(hockey).to_excel(xl, sheet_name="hockey", index=False)
    print(f"{len(countries)} countries, {len(hockey)} hockey rows -> {out}")


if __name__ == "__main__":
    main()

