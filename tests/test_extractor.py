from extractor.clean import countries_frame, hockey_frame
from extractor.parsers import last_page_number, parse_countries, parse_hockey

COUNTRIES = """
<div class="col-md-4 country"><h3 class="country-name"><i class="flag-icon"></i> Andorra</h3>
<div class="country-info"><strong>Capital:</strong> <span class="country-capital">Andorra la Vella</span><br>
<strong>Population:</strong> <span class="country-population">84000</span><br>
<strong>Area (km<sup>2</sup>):</strong> <span class="country-area">468.0</span><br></div></div>
<div class="col-md-4 country"><h3 class="country-name"> Afghanistan</h3>
<div class="country-info"><span class="country-capital">Kabul</span>
<span class="country-population">29,121,286</span><span class="country-area">647500.0</span></div></div>
"""
HOCKEY = """
<table><tr class="team"><td class="name"> Boston Bruins </td><td class="year">1990</td>
<td class="wins">44</td><td class="losses">24</td><td class="ot-losses"></td>
<td class="pct text-success">0.55</td><td class="gf">299</td><td class="ga">264</td><td class="diff">35</td></tr></table>
<ul class="pagination"><li><a href="/pages/forms/?page_num=1">1</a></li>
<li><a href="/pages/forms/?page_num=24">24</a></li></ul>
"""


def test_parse_countries():
    rows = parse_countries(COUNTRIES)
    assert rows[0] == {"country": "Andorra", "capital": "Andorra la Vella", "population": 84000, "area_km2": 468.0}
    assert rows[1]["population"] == 29121286


def test_countries_density_sorted():
    df = countries_frame(parse_countries(COUNTRIES))
    assert df.iloc[0]["country"] == "Andorra"
    assert df.iloc[0]["density_per_km2"] == round(84000 / 468.0, 2)


def test_parse_hockey_and_pages():
    rows = parse_hockey(HOCKEY)
    assert rows[0]["team"] == "Boston Bruins" and rows[0]["goals_for"] == 299
    assert last_page_number(HOCKEY) == 24
    df = hockey_frame(rows)
    assert df.loc[0, "goal_diff"] == 35 and df.loc[0, "win_pct"] == round(44 / 68, 3)
