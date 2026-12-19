# PRODIGY_DS_01

Data Science Internship, Prodigy InfoTech, Task 01: visualize the distribution of a variable.

**Dataset:** World Bank WDI, "Population, total" (SP.POP.TOTL). 217 countries, year 2024. Aggregates such as "World" were removed using the country metadata file.

## Charts
- `histogram_population.png`: histogram of country populations (log scale, because the data is heavily right-skewed)
- `bar_countries_by_region.png`: number of countries per region
- `bar_top10_population.png`: ten most populous countries

## Key findings
- The median country has about 6.6 million people, while India and China each exceed 1.4 billion.
- Most countries are small; a few giants dominate the total.

## Run
```
pip install pandas matplotlib
python task01.py
```