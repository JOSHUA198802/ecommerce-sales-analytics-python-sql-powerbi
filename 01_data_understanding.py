import pandas as pd
pd.set_option('display.max_columns', None)
sales_df = pd.read_csv("Updated_sales.csv")
print(sales_df.head())
print(sales_df.shape)
print(sales_df.columns)

sales_df.info()
print(sales_df.isnull().sum())
print(sales_df[sales_df.isnull().any(axis=1)].head())