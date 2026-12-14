# Swynex Technologies - Data Cleaning Project

## Overview
This project cleans the `retail-sales-raw.csv` dataset for a simulated retail profitability analysis. 

## Tools Used
* Python 3
* pandas (Data manipulation)
* numpy (Mathematical operations)

## Workflow & Assumptions
1. **Raw Data Preservation:** The original `retail-sales-raw.csv` was never modified. 
2. **Duplicates:** Exact duplicate rows were identified using `df.duplicated()`. We kept the first occurrence and removed subsequent identical rows.
3. **Invalid Dates:** Dates were strictly parsed using `pd.to_datetime(errors='coerce')`. Rows with unparseable dates were quarantined to `data/quarantined_invalid_dates.csv`.
4. **Missing Prices:** Rows missing a `unit_price` were quarantined to `data/quarantined_missing_prices.csv` rather than imputed, to prevent skewing profitability calculations.
5. **Standardization:** Text fields like `category` and `region` were trimmed of whitespace and standardized to Title Case (e.g., 'home ' -> 'Home').
6. **Revenue Calculation:** A new column `revenue` was created (`quantity * unit_price`). If a record was returned (`returned == 1`), the revenue was set to 0.

## Limitations
* The quarantine files are kept separate; they should be manually reviewed by a stakeholder to decide if the missing prices can be looked up in a master database.

## How to Reproduce
1. Ensure `retail-sales-raw.csv` is in the `data/` folder.
2. Run `python scripts/clean_data.py`.
3. View results in `data/retail-sales-clean.csv`.