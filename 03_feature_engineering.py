import pandas as pd

sales_df = pd.read_csv("clean_sales.csv")
sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])

sales_df["Sales"] = sales_df["Quantity Ordered"] * sales_df["Price Each"]

print(sales_df.head())
print(sales_df["Sales"].dtype)
print(sales_df.info())
sales_df["Month"] = sales_df["Order Date"].dt.month

print(sales_df[["Order Date", "Month"]].head())

sales_df["City"] = sales_df["Purchase Address"].apply(lambda x: x.split(",")[1])

print(sales_df[["Purchase Address", "City"]].head())
sales_df["Hour"] = sales_df["Order Date"].dt.hour

print(sales_df[["Order Date", "Hour"]].head())
sales_df["Hour"] = sales_df["Order Date"].dt.hour

print(sales_df["Hour"].dtype)
sales_df["Day_of_Week"] = sales_df["Order Date"].dt.day_name()

print(sales_df[["Order Date", "Day_of_Week"]].head())
sales_df.to_csv("featured_sales.csv", index=False)

print("Dataset enriquecido guardado correctamente")
sales_df.to_csv("featured_sales.csv", index=False)

print("Dataset enriquecido guardado correctamente")