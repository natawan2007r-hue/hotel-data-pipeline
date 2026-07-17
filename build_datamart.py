import pandas as pd
from sqlalchemy import create_engine

# connect to clean database
engine = create_engine('sqlite:///ota_data_warehouse.db')

#sql select query
sql_query = """ SELECT 
    CASE 
        WHEN lead_time <= 7 THEN '0-7 Days (Ultra-Short)'
        WHEN lead_time <= 30 THEN '8-30 Days (Short Lead)'
        WHEN lead_time <= 90 THEN '31-90 Days (Medium Lead)'
        WHEN lead_time <= 180 THEN '91-180 Days (Long Lead)'
        ELSE '180+ Days (Ultra-Long)'
    END AS lead_time_bucket,
    COUNT(*) AS total_bookings,
    SUM(is_canceled) AS total_cancellations,
    -- calculate the percentage of canceled rooms per bucket
    ROUND(CAST(SUM(is_canceled) AS REAL) / COUNT(*) * 100, 2) AS cancellation_rate
FROM 
    hotel_bookings
GROUP BY 
    CASE 
        WHEN lead_time <= 7 THEN '0-7 Days (Ultra-Short)'
        WHEN lead_time <= 30 THEN '8-30 Days (Short Lead)'
        WHEN lead_time <= 90 THEN '31-90 Days (Medium Lead)'
        WHEN lead_time <= 180 THEN '91-180 Days (Long Lead)'
        ELSE '180+ Days (Ultra-Long)'
    END
ORDER BY 
    -- sort by chronological
    MIN(lead_time) ASC; """

#read the sql database
datamart = pd.read_sql(sql_query, con=engine)
#turn dataframe into csv
datamart.to_csv('mart_cancellation_velocity.csv', index=False)


