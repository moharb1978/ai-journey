import pandas as pd

df = pd.read_csv("orders.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df["customer"])
df["total"] = df["quantity"] * df["price"]
print(df)

big = df[df["total"] > 1000]
print(big)
by_city = df.groupby("city")["total"].sum()
print(by_city)

by_customer = df.groupby("customer")["total"].sum()
print(by_customer.sort_values(ascending=False))
total_sum = df["total"].sum()
print(total_sum)
quantity_grater_2 = df[df["quantity"] > 2]
print(quantity_grater_2)


by_product = df.groupby("product")["price"].mean()
print(by_product)

top = df.sort_values(by="total", ascending=False)
print(top.head(3))
print(top.head(1))

sales = pd.read_csv("sales.csv")
print(sales.shape)
print(sales.columns)
sales["total"] = sales["quantity"] * sales["price"]
print(sales["total"].sum())