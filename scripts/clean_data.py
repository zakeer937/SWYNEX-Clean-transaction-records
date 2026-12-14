import numpy as np
import pandas as pd


# -- 1. Load Data --
#Keeping the raw file untouched

raw_file = 'data/retail-sales-raw.csv'
clean_file = 'data/retail-sales-clean.csv'

df = pd.read_csv(raw_file)
print(f"Original Row Count: {len(df)}")

# -- 2. Handle exact duplicates
duplicates_count = df.duplicated().sum()
print(f"Row Count after removing duplicates: {len(df)}")

# -- 3. Handle Invalid Dates --
# Convert date to datetime, setting invalid parsing to NaT (Not a Time)
df['date'] = pd.to_datetime(df['date'], errors = 'coerce')

#Find Invalid Dates
invalid_dates_mask = df['date'].isna()
invalid_dates_df = df[invalid_dates_mask]


# Quarantine them (save to a separate file and remove from main df)
invalid_dates_df.to_csv('data/quarentined_invalid_dates.csv', index = False)
print(f"Quarentined {len(invalid_dates_df)} rows with invalid dates.")
df = df.dropna(subset=['date'])

# Format date back to YYYY-MM-DD for the clean output
df['date'] = df['date'].dt.strftime('%Y-%m-%d')

# -- 4. Handle missing Prices --
missing_price_mask = df['unit_price'].isna()
missing_price_df = df[missing_price_mask]


#Quarentine them
missing_price_df.to_csv('data/quarentines_missing_prices.csv', index = False)
print(f"Quarentined {len(missing_price_df)} rows with missing unit prices.")
df = df.dropna(subset=['unit_price'])


# --5. Standardize Text (Trimming) --
df['category'] = df['category'].str.strip().str.title() # eg. 'home ' -> 'Home'
df['region'] = df['region'].str.strip().str.title()


# -- 6. Calculate Revenue --
# We create a 'revenue' column. If returned == 1, revenue is 0.
df['revenue'] = np.where(df['returned'] == 0, df['quantity'] * df['unit_price'], 0)


# --7. Reconcile and Export --
print(f"Final clean row count: {len(df)}")
print(f"Reconciliation: {len(df)} clean + {len(invalid_dates_df)} invalid dates + {len(missing_price_df)} missing prices = {len(df) + len(invalid_dates_df) + len(missing_price_df)}")

df.to_csv(clean_file, index = False)
print(f"Clean Data saved to: {clean_file}")
