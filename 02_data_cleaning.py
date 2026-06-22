import pandas as pd

sales_df = pd.read_csv("Updated_sales.csv")
print("Filas antes de limpiar:", sales_df.shape[0])
sales_df = sales_df.dropna(how="all")
sales_df = sales_df[sales_df["Quantity Ordered"] != "Quantity Ordered"]
print("Filas después de eliminar encabezados:", sales_df.shape[0])
print("Filas después de limpiar:", sales_df.shape[0])

sales_df["Quantity Ordered"] = sales_df["Quantity Ordered"].astype(int)
print(sales_df["Quantity Ordered"].dtype)

sales_df["Price Each"] = sales_df["Price Each"].astype(float)
print(sales_df["Price Each"].dtype)

sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])
print(sales_df["Order Date"].dtype)

print(sales_df.info())

sales_df.to_csv("clean_sales.csv", index=False)

print("Dataset limpio guardado correctamente")