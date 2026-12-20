import pandas as pd

customers = pd.DataFrame({
    "CustomerID": [201, 202, 203, 204, 205, 206],
    "CustomerName": ["Alice", "Bob", "Charlie", "David", "Emma", "Frank"],
    "City": ["Seoul", "Busan", "Incheon", "Seoul", "Daegu", "Busan"]
})

orders = pd.DataFrame({
    "OrderID": [3001, 3002, 3003, 3004, 3005, 3006, 3007, 3008],
    "CustomerID": [201, 202, 201, 204, 207, 203, 202, 205],
    "ProductID": [501, 502, 503, 501, 504, 502, 505, 503],
    "Quantity": [2, 1, 3, 1, 2, 4, 1, 2]
})

products = pd.DataFrame({
    "ProductID": [501, 502, 503, 504, 505, 506],
    "ProductName": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"],
    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories", "Electronics"],
    "Price": [1200, 25, 75, 300, 100, 60]
})

print(f"Customer's Table:\n{customers}\nOrders' Table:\n{orders}\nProducts' Table\n{products}")
print("Shapes: ", customers.shape, orders.shape, products.shape)
print("customers and orders: ", customers.columns.intersection(orders.columns))
print("customers and products: ", customers.columns.intersection(products.columns))
print("orders and products: ", orders.columns.intersection(products.columns))


# Customer and order integration
cus_ord = pd.merge(customers, orders)
print(cus_ord)
print("Orders with matching CustomerID:\n", cus_ord["CustomerID"].unique())  # Since the merged df is created using inner it already contains only those records that have key in both dfs.
print("Orders whose CustomerID does not exist in the customers dataset: ", orders.loc[~orders["CustomerID"].isin(customers["CustomerID"]), "OrderID"])


# Product Integration
final = pd.merge(cus_ord, products, on="ProductID")
print(final)
final["TotalPrice"] = final["Quantity"]*final["Price"]
print(final["TotalPrice"])


# Left merge analysis
prod_ord = pd.merge(products, orders, how="left")
print(prod_ord)
print("Products that have never been ordered: ",prod_ord.loc[prod_ord["OrderID"].isna(), "ProductName"]) # These products still remain in the result because left merge keeps all the records from the left df. In this case these records are in the left df hence, they're retained in the merged df as well.


# Outer merge analysis
outer = pd.merge(customers, orders, how="outer")
print(outer)
print("Unmatched from Orders dataset: ", outer.loc[outer["OrderID"].isna(), "CustomerID"])
print("Unmatched from Customers dataset: ", outer.loc[outer["CustomerName"].isna(), "CustomerID"])


# Different key names
copy = orders.copy()
copy.rename(columns={"CustomerID": "BuyerID"}, inplace=True)
copy_merged = pd.merge(customers, copy, left_on="CustomerID", right_on="BuyerID")
print(copy_merged)


# Final Business Dataset
final_business_dataset = final[["OrderID", "CustomerID", "CustomerName", "City", "ProductName", "Category", "Quantity", "Price", "TotalPrice"]]
print(final_business_dataset)
print(final_business_dataset.shape)


# Business Analysis
print("Total Revenue: ", final_business_dataset["TotalPrice"].sum())
print("Total Quantity Sold: ", final_business_dataset["Quantity"].sum())
product_revenue = final_business_dataset.groupby("ProductName")["TotalPrice"].sum()
print("Highest-Revenue Product: ", product_revenue.idxmax())
group = final_business_dataset.groupby(["CustomerName"])["TotalPrice"].sum()
print("Highest Total Spending Customer: ", group.idxmax())


'''
1. Why is CustomerID used to connect customers with orders?
   CustomerID connects customers with orders because it serves as a common identifier in both datasets.

2. Why is ProductID used to connect orders with products?
   ProductID connects orders with products because it identifies which product each order refers to.

3. What happens to an order if its CustomerID doesn't exist in the customers DataFrame during an inner merge?
   An order with no matching CustomerID is excluded because an inner merge retains only matching records.

4. Why might a left merge be useful when analyzing products that have never been ordered?
   A left merge preserves all products, allowing us to identify products without matching orders.
   
5. Why is combining multiple datasets important before performing business analysis or training an ML model?
   Combining datasets provides a more complete representation of real-world entities, enabling better business analysis and meaningful ML features.
'''