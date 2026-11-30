import pandas as pd
# orders.csv-i ai dan goturdum:

orders = pd.read_csv("orders.csv")

print("First 10 Orders :")
print(orders.head(10))

orders_count = orders["Customer"].value_counts()

print("\nCustomers order count: ")
print(orders_count)

max_amount = orders["Amount"].max()
print("\nMax amount: ")
print(max_amount)

min_amount = orders["Amount"].min()
print("\nMin amount: ")
print(min_amount)


total_amount = orders["Amount"].sum()
print("\nTotal amount: ")
print(total_amount)