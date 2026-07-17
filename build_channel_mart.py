import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///ota_data_warehouse.db')

sql_query = """ SELECT "distribution_channel", COUNT(*) AS 'Total_Bookings',  SUM("is_canceled") AS 'Total_Cancellations', AVG(CASE WHEN is_canceled = 0 THEN adr END) AS 'Avg_Realized_ADR' 
FROM "hotel_bookings"
GROUP BY "distribution_channel";

"""

mart_distri = pd.read_sql(sql_query, con=engine)
mart_distri.to_csv('mart_distribution_yield.csv', index=False)