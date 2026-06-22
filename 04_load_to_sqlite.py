import pandas as pd
import sqlite3

sales_df = pd.read_csv("featured_sales.csv")

conn = sqlite3.connect("sales.db")

sales_df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Base de datos creada correctamente")

conn.close()

