"""PRODIGY_DS_01 - Distribution of world population by country (World Bank WDI)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

YEAR = "2024"

pop = pd.read_csv("population.csv", skiprows=4)
meta = pd.read_csv("metadata.csv")

# Keep real countries only (aggregates like "World" have no Region)
df = pop.merge(meta[["Country Code", "Region"]], on="Country Code")
df = df[df["Region"].notna()][["Country Name", "Region", YEAR]].dropna()
df.columns = ["Country", "Region", "Population"]
print(f"{len(df)} countries | median population: {df.Population.median():,.0f}")

def millions(x, _):
    return f"{x/1e6:,.0f}M" if x >= 1e6 else f"{x/1e3:,.0f}K"

# 1) Histogram (log scale because the data is heavily skewed)
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(np.log10(df.Population), bins=20, color="#4c6ef5", edgecolor="white")
ticks = np.arange(4, 10)
ax.set_xticks(ticks)
ax.set_xticklabels([millions(10**t, None) for t in ticks])
ax.set_xlabel("Population (log scale)")
ax.set_ylabel("Number of countries")
ax.set_title(f"Distribution of Country Populations, {YEAR}")
plt.tight_layout(); plt.savefig("histogram_population.png", dpi=150); plt.close()

# 2) Bar chart: number of countries per region
reg = df.Region.value_counts().sort_values()
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(reg.index, reg.values, color="#12b886")
for i, v in enumerate(reg.values):
    ax.text(v + 0.3, i, str(v), va="center")
ax.set_xlabel("Number of countries")
ax.set_title("Countries per World Bank Region")
plt.tight_layout(); plt.savefig("bar_countries_by_region.png", dpi=150); plt.close()

# 3) Bar chart: top 10 most populous countries
top = df.nlargest(10, "Population").sort_values("Population")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(top.Country, top.Population, color="#f76707")
ax.xaxis.set_major_formatter(FuncFormatter(millions))
ax.set_xlabel("Population")
ax.set_title(f"Top 10 Most Populous Countries, {YEAR}")
plt.tight_layout(); plt.savefig("bar_top10_population.png", dpi=150); plt.close()
print(top.iloc[::-1][["Country", "Population"]].to_string(index=False))
