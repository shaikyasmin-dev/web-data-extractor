# Web Data Extractor (lxml + XPath)

Extracts structured data from two practice pages on scrapethissite.com:
country facts (name, capital, population, area) and paginated hockey team stats.
Uses XPath, handles pagination, cleans data with Pandas/NumPy
(population density, goal difference, win percentage) and exports to Excel.

## Run
```bash
pip install -r requirements.txt
python -m extractor.run
pytest
```
