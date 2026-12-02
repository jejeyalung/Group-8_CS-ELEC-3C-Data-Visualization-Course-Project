# Does Growth Create Jobs? An Examination of the Growth–Unemployment Link Across Income Groups

CS ELEC 3C – Data Analysis and Visualization, Final Course Project (SDG 8)
Group 8, 4CSC, University of Santo Tomas: Christian Michael T. Delos Santos, Raymond Austin G. Concepcion, Julian Edison V. Yalung

**Published dashboard (Tableau Public):**
https://public.tableau.com/app/profile/julian.edison.yalung/viz/Group8_CSELEC3CDataVisualizationCourseProject/AnalystView

## Repository contents

| File | What it is |
|---|---|
| `cleaned_final.csv` | Prepared dataset: 4,123 economy-years (217 economies, 2005–2023), one row per economy-year |
| `Group 8_CS ELEC 3C–Data Visualization Course Project.twbx` | Tableau packaged workbook with Figures 3–8, the KPI table, and both dashboard views (Analyst and Newsroom) |
| `data_preparation.tflx` | Tableau Prep packaged flow that builds `cleaned_final.csv` from the raw files (inputs are bundled inside) |
| `eda_figures.py` | Python script that reproduces Figures 1 and 2 |
| `raw/` | Source files: World Bank DataBank WDI extract (`..._Data.csv`), `WDICountry.csv`, `OGHIST.xlsx` |
| `paper/` | Final report (PDF) |

## Data sources

- World Bank, World Development Indicators (DataBank), retrieved September 5, 2026: GDP growth (NY.GDP.MKTP.KD.ZG), GDP per capita growth (NY.GDP.PCAP.KD.ZG), GDP per capita in constant 2015 US$ (NY.GDP.PCAP.KD), unemployment, total, modeled ILO estimate (SL.UEM.TOTL.ZS), population (SP.POP.TOTL).
- `WDICountry.csv` (WDI country metadata): used to drop the 48 aggregate rows and attach regions.
- `OGHIST.xlsx` (World Bank historical income classifications): FY(t+2) classification assigned to data year t, so FY25 is matched to 2023.

## Data preparation (summary)

Done in Tableau Prep Builder; no values were imputed.

1. Pivot the DataBank extract to one row per economy-year; convert ".." to null; drop footer rows.
2. Join `WDICountry.csv` on ISO3 and drop aggregates (rows with no region).
3. Reshape `OGHIST.xlsx` to long format and join the income group on ISO3 and year. Economy-years with no classification are labeled "Unclassified".
4. Compute `d_unemp` = unemployment(t) − unemployment(t−1), in percentage points.
5. Flag `is_complete` = 1 when `gdp_growth`, `unemployment` and `d_unemp` are all present.

All analysis uses `is_complete = 1` and excludes "Unclassified", leaving 3,283 economy-years from 186 economies, 2006–2023.

## Field dictionary (`cleaned_final.csv`)

| Field | Description |
|---|---|
| `iso3`, `country_name`, `region` | Economy identifiers and World Bank region |
| `year` | Calendar year |
| `income_group` | World Bank income group held in that year |
| `gdp_growth` | Real GDP growth, annual % |
| `gdp_pc_growth` | Real GDP per capita growth, annual % |
| `gdp_pc_const` | GDP per capita, constant 2015 US$ |
| `unemployment` | Unemployment rate, % of labor force (ILO modeled) |
| `population` | Total population |
| `d_unemp` | Change in unemployment rate from the previous year, pp |
| `is_complete` | 1 if gdp_growth, unemployment and d_unemp are all present |

## How to reproduce

**Prepared dataset (Tableau Prep Builder 2024.x or later):**
open `data_preparation.tflx`. Before running, point the output step to a folder on your computer (it was saved with a local Windows path), then run the flow to regenerate `cleaned_final.csv`.

**Figures 1–2 (Python 3.9+):**

```bash
pip install pandas matplotlib
python eda_figures.py
```

This writes `figure1_missing_values.png` and `figure2_gdp_growth_hist.png` and prints the row counts and median growth (3.44%).

**Figures 3–8 and the dashboard (Tableau Desktop or Tableau Public, 2024.x or later):**
open `Dataviz Final Project.twbx`. The data extract is packaged inside, so no reconnection is needed.

The fitted slopes and R² use Tableau LOD calculations, for example:

```
Slope:  {FIXED [Income Group]: COVARP([Gdp Growth],[D Unemp]) / VARP([Gdp Growth])}
R2:     {FIXED [Income Group]: CORR([Gdp Growth],[D Unemp])}^2
```

The `Is Complete = 1` and `Income Group` filters must be added to context for these to match the paper.

## AI use

Claude (Anthropic) was used during this project, as described in the AI Use Disclosure section of the paper.
