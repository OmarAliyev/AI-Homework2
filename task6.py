
import pandas as pd

customers = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Name": ["Ali", "Leyla", "Murad", "Aysel", "Nigar"],
    "City": ["Baku", "Ganja", "Sumgayit", "Baku", "Ganja"]
})

orders = pd.DataFrame({
    "Customer ID": [1, 2, 1, 3, 4, 5, 2, 3],
    "Order": [
        "Laptop", "Phone", "Mouse", "Keyboard",
        "Monitor", "Headphones", "Tablet", "Mouse"
    ],
    "Cost": [1500, 900, 50, 120, 300, 80, 400, 45]
})

print("Customers: ")
print(customers)

print("\nOrders: ")
print(orders)

merged_df = pd.merge(
    customers,
    orders,
    left_on="ID",
    right_on="Customer ID"
)

print("\nMerged DataFrame: ")
print(merged_df)

result = merged_df.groupby(
    ["ID", "Name", "City"]
)["Cost"].sum().reset_index()

print("\nTotal cost for each customer: ")
print(result)
