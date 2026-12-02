"""Reproduce Figures 1 and 2 of the paper from cleaned_final.csv.

Figure 1: missing values by indicator (all 4,123 economy-years, 2005-2023)
Figure 2: distribution of real GDP growth (complete, classified economy-years, 2006-2023)

Usage:  python eda_figures.py
Needs:  pandas, matplotlib
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_final.csv", encoding="utf-8-sig")

# ---------- Figure 1: missing values by indicator ----------
labels = {
    "d_unemp": "Change in unemployment (d_unemp)",
    "unemployment": "Unemployment rate (unemployment)",
    "gdp_pc_const": "GDP per capita, const. 2015 US$ (gdp_pc_const)",
    "gdp_growth": "GDP growth (gdp_growth)",
    "gdp_pc_growth": "GDP per capita growth (gdp_pc_growth)",
    "population": "Population (population)",
}
miss = df[list(labels)].isna().sum().sort_values()
fig, ax = plt.subplots(figsize=(8, 3.5))
ax.barh([labels[c] for c in miss.index], miss.values, color="#2171b5")
for i, v in enumerate(miss.values):
    ax.text(v + 8, i, f"{v} ({v / len(df):.1%})", va="center", fontsize=9)
ax.set_xlabel(f"Missing economy-years (of {len(df):,})")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("figure1_missing_values.png", dpi=300)

# ---------- Figure 2: GDP growth histogram ----------
d = df[(df.is_complete == 1) & (df.income_group != "Unclassified")]
g = d.gdp_growth
shown = g[g.between(-20, 20)]
med = g.median()
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(shown, bins=40, color="#2171b5", edgecolor="white")
ax.axvline(med, color="#252525", ls="--", lw=1)
ax.text(med + 0.4, ax.get_ylim()[1] * 0.92, f"Median {med:.2f}%", fontsize=9)
ax.set_xlabel("Real GDP growth (annual %)")
ax.set_ylabel("Number of economy-years")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("figure2_gdp_growth_hist.png", dpi=300)

print(f"rows={len(df)}, complete classified={len(d)}, "
      f"outside +/-20%={len(g) - len(shown)}, median={med:.2f}")
