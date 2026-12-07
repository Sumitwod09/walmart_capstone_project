# Walmart Retail Operations: Store Sales & 12-Week Inventory Command

An end-to-end Retail Demand Diagnostics, Statistical Root-Cause Analysis, and Time-Series Forecasting solution across **45 Walmart outlets**, combining a full Jupyter analytical workflow (`walmart_capstone_project.ipynb`), a **Random Forest time-series regression pipeline** generating **540 store-week forecasts**, and an interactive **Walmart Retail Link** web application built with **Streamlit** and **Plotly**.

**Live Application:** `<YOUR_STREAMLIT_APP_URL>`  
**Repository:** [github.com/Sumitwod09/walmart_capstone_project](https://github.com/Sumitwod09/walmart_capstone_project)

---

## Business Problem & Objectives

Multi-outlet retail chains face recurring inventory imbalances: stockouts during peak seasonal surges and excess carrying costs during post-holiday slowdowns. Using historical weekly store records (`6,435` observations across `45` stores from `2010-02-05` to `2012-10-26`), this project solves two core operational mandates:

1. **Diagnostic Analytics (Business Questions 1a to 1f):** Quantify how macroeconomic and seasonal factors impact store-level revenue and explain *why* demand shifts across outlets.
2. **Predictive Supply-Chain Forecasting (12-Week Horizon):** Forecast weekly revenue for every individual store over the next 12 weeks (`45 stores x 12 weeks = 540 predictions`) to guide distribution center replenishment and safety-stock allocation.

---

## Key Analytical Findings (Questions 1a to 1f)

- **1a. Local Unemployment Rate Impact:** Unemployment affects outlets unevenly depending on regional demographics rather than uniformly across the chain. Stores with statistically significant negative Pearson correlations ($r < 0, p < 0.05$) experience measurable basket compression when local joblessness rises.
- **1b. Seasonal Demand Cycles:** Weekly sales follow a repeatable annual rhythm across all three years, surging sharply during **Week 47 (Thanksgiving & Black Friday)** and peaking in **Weeks 51 to 52 (Christmas holiday shopping)** before cooling in January.
- **1c. Regional Temperature Elasticity:** Temperature exhibits store-specific rather than chain-wide linear effects, with colder Q4 weather coinciding with peak holiday shopping in northern outlets while extreme summer heat slightly shifts foot traffic in warmer regions.
- **1d. Consumer Price Index (CPI) Pressure:** CPI trends steadily upward across 2010 to 2012. High-volume essential-goods outlets display positive nominal revenue co-movement, whereas price-sensitive regional outlets show negative elasticity as inflation dampens discretionary spend.
- **1e & 1f. Top vs. Lowest Performing Outlets:** **Store #20**, **Store #4**, and **Store #14** lead the chain (averaging over `$2.0M+/week`), while **Store #33** records the lowest average weekly volume (`~$260K/week`). A two-sample Welch's t-test confirms the revenue gap between the top and bottom outlets is statistically overwhelming ($p < 0.0001$), reflecting differences in store footprint and market density.

---

## Forecasting Architecture & Methodology

1. **Temporal Integrity & Date Normalization:** Explicitly parsed `DD-MM-YYYY` timestamps and sorted chronologically by `(Store, Date)` to prevent day-month inversion and ensure balanced 143-week store panels.
2. **Leakage-Free Feature Engineering:**
   - **Autoregressive Lags:** Store-level lagged sales (`Lag_1`, `Lag_2`, `Lag_4`, `Lag_52`) capturing short-term momentum and year-over-year seasonality.
   - **Rolling Demand Signals:** Shifted 4-week rolling mean and rolling standard deviation per store.
   - **Calendar & Macro Covariates:** `Holiday_Flag`, `Week_of_Year`, `Month`, `Quarter`, `Temperature`, `Fuel_Price`, `CPI`, and `Unemployment`.
3. **Temporal Holdout Validation & Recursive Inference:**
   - Validated **Random Forest Regressor** against **Gradient Boosting Regressor** using the final 12 historical weeks per store as a temporal holdout set (`RMSE`, `MAE`, `MAPE`).
   - Retrained the winning Random Forest pipeline on all historical observations and executed recursive 12-week forecasting across all 45 outlets, exporting `540` store-week predictions to `walmart_12week_forecast.csv`.

---

## Interactive Dashboard Features (`app.py`)

Designed with a high-contrast **Walmart Retail Design System** (Bentonville Deep Navy `#001E60`, Walmart Blue `#0053E2`, Spark Yellow `#FFC220`, and crisp `#F4F6F9` retail surfaces):

- **Target Store & Benchmark Controls:** Switch across all 45 stores (labeled with chain rank `#1` to `#45`), adjust the historical lookback window (`26` to `143` weeks), and overlay either the **45-Store Chain Average** or any peer store.
- **Interactive Safety Stock Simulator (`0%` to `25%`):** Dynamically calculates recommended weekly inventory stock targets above raw predicted sales and exports store-specific replenishment schedules as downloadable CSVs.
- **Plain-English Root-Cause Diagnostics:** Translates Pearson correlations ($r, p$-values), OLS regression slopes, and holiday uplift percentages into clear operational guidance for store managers.

---

## Repository Structure

```text
walmart_capstone_project/
├── app.py                          # Walmart-branded interactive Streamlit dashboard
├── walmart_capstone_project.ipynb  # Complete EDA, statistical tests (1a-1f) & Random Forest notebook
├── Walmart DataSet.csv             # Historical weekly sales & macro dataset (6,435 rows, 45 stores)
├── walmart_12week_forecast.csv     # 12-week Random Forest store-level forecast (540 rows)
├── requirements.txt                # Python dependencies for Streamlit Community Cloud
├── .streamlit/config.toml          # High-contrast Walmart light-mode theme configuration
├── .gitignore                      # Git exclusion rules
└── README.md                       # Project documentation
