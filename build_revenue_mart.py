import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///ota_data_warehouse.db')

#extract booking_month total_booking, avg_adr
sql_query = """ SELECT strftime("%Y-%m", arrival_date) AS 'Booking_month', COUNT(*) AS 'Total_booking', AVG("adr") AS 'avg_adr' FROM "hotel_bookings"
WHERE "is_canceled" = 0
GROUP BY strftime("%Y-%m", arrival_date)
ORDER BY "Booking_month" ASC; """

#to csv
revenue_df = pd.read_sql(sql_query, con=engine)
revenue_df.to_csv('mart_revenue_dynamics.csv', index=False)