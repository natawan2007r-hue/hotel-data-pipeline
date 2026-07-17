import pandas as pd
from sqlalchemy import create_engine

# 1. The Extract Phase
print("Initiating Extraction Phase...")
raw_ota_data = pd.read_csv('hotel_bookings.csv', low_memory=False)
print(f"Extraction Complete. Loaded {raw_ota_data.shape[0]} rows and {raw_ota_data.shape[1]} columns.\n")

######## The Diagnostics ###########################################################

#print("--- SYSTEM X-RAY ---")
#raw_ota_data.info()
#print("\n")

#print("--- (MISSING DATA) ---")
# Calculating missing values
#missing_data = raw_ota_data.isnull().sum().sort_values(ascending=False)
#print(missing_data.head(10))
#print("\n")

#print("--- (SUMMARY STATISTICS) ---")
#print(raw_ota_data.describe())

###################################################################################
# 2.Transform Phase 

# 2.1. The Transform Phase (null value handling)
raw_ota_data.drop(columns= 'company', inplace= True)
raw_ota_data['agent'] = raw_ota_data['agent'].fillna(0)
raw_ota_data['country'] = raw_ota_data['country'].fillna('Unknown')

print("Transform Step 1 Complete: Voids scrubbed.")

# 2.2. The Transform Phase (data type conversion)
raw_ota_data['agent'] = raw_ota_data['agent'].astype('Int64')

# 2.3. Date conversion
raw_ota_data['arrival_date_year'] = raw_ota_data['arrival_date_year'].astype('str')
raw_ota_data['arrival_date_day_of_month'] = raw_ota_data['arrival_date_day_of_month'].astype('str')
raw_ota_data['arrival_date'] = raw_ota_data['arrival_date_year'].str.cat([raw_ota_data['arrival_date_day_of_month'], raw_ota_data['arrival_date_month']], sep=' ')
raw_ota_data['arrival_date'] = pd.to_datetime(raw_ota_data['arrival_date'])
raw_ota_data.drop(columns=['arrival_date_year', 'arrival_date_month', 'arrival_date_day_of_month'], inplace=True)
print("Transform Step 2 Complete: Date conversion successful.")


# --- PHASE 3: LOAD ---
print("Initiating Load Phase...")

# 1. Forge the connection to a local SQLite database file (it will create this file if it doesn't exist)
engine = create_engine('sqlite:///ota_data_warehouse.db')
raw_ota_data.to_sql('hotel_bookings', con=engine, if_exists='replace', index=False)