"""XPath-based parsers (lxml). No network code here, so they are easy to test."""
from lxml import html


def _num(text, cast=float):
    text = (text or "").strip().replace(",", "")
    return cast(text) if text else None


def parse_countries(page):
    tree = html.fromstring(page)
    rows = []
    for c in tree.xpath('//div[contains(@class, "country")]'):
        name = c.xpath('string(.//h3[contains(@class, "country-name")])').strip()
        if not name:
            continue
        rows.append(
            {
                "country": name,
                "capital": c.xpath('string(.//span[@class="country-capital"])').strip(),
                "population": _num(c.xpath('string(.//span[@class="country-population"])'), int),
                "area_km2": _num(c.xpath('string(.//span[@class="country-area"])')),
            }
        )
    return rows


def parse_hockey(page):
    tree = html.fromstring(page)
    rows = []
    for tr in tree.xpath('//tr[@class="team"]'):
        cell = lambda cls: tr.xpath(f'string(./td[contains(@class, "{cls}")])').strip()
        rows.append(
            {
                "team": cell("name"),
                "year": _num(cell("year"), int),
                "wins": _num(cell("wins"), int),
                "losses": _num(cell("losses"), int),
                "goals_for": _num(cell("gf"), int),
                "goals_against": _num(cell("ga"), int),
            }
        )
    return rows


def last_page_number(page):
    """Highest page number found in the pagination links (1 if none)."""
    nums = html.fromstring(page).xpath('//ul[contains(@class, "pagination")]//a/@href')
    found = [int(h.split("page_num=")[1]) for h in nums if "page_num=" in h]
    return max(found, default=1)
