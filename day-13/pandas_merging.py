import pandas as pd

customers = pd.DataFrame({
    "CustomerID": [101, 102, 103, 104, 105, 106],
    "Name": ["Alex", "Sam", "John", "Emma", "David", "Sara"],
    "City": ["Seoul", "Busan", "Incheon", "Daegu", "Seoul", "Busan"]
})

orders = pd.DataFrame({
    "OrderID": [1001, 1002, 1003, 1004, 1005, 1006, 1007],
    "CustomerID": [101, 102, 101, 104, 107, 102, 107],
    "Amount": [250, 400, 150, 300, 500, 200, 350]
})

print(customers)
print(orders)
print(customers.shape, customers.columns)
print(orders.shape, orders.columns)
print(customers.columns.intersection(orders.columns))


# Inner Merge
merged = pd.merge(customers, orders, on="CustomerID", how="inner")
print(merged)
print("Customers with matching orders:\n", merged["Name"])  # Since the merged df is created using inner it already contains only those customers who have key in both dfs.


# Left Merge
left = pd.merge(customers, orders, how="left")
print(left)
print("Customers with no orders:\n", left.loc[left[["OrderID", "Amount"]].isna().any(axis=1), "Name"])


# Right Merge
right = pd.merge(customers, orders, how="right")
print(right)
print("Orders with no customer info:\n", right.loc[right[["Name", "City"]].isna().any(axis=1), "OrderID"])


# Outer Merge
outer = pd.merge(customers, orders, how="outer")
print(outer)
unmatched = outer[~outer["CustomerID"].isin(merged["CustomerID"])]
print("Unmatched records:\n", unmatched)


# Different key names
copy = orders.copy()
copy.rename(columns={"CustomerID": "BuyerID"}, inplace=True)
print(copy)
copy_merged = pd.merge(customers, copy, left_on="CustomerID", right_on="BuyerID")
print(copy_merged)


# DataFrame Join
copy_customer = customers.copy()
copy_customer = copy_customer.set_index("CustomerID")
copy_order = orders.copy()
copy_order = copy_order.set_index("CustomerID")
print(copy_customer.join(copy_order))


# Final Comparison
print("Shapes: ", merged.shape, left.shape, right.shape, outer.shape)  # Because all 4 are merged in different ways. Inner: Only matching keys(present in both df), left: everything from left, right: everything from right, outer: merge both(both matched and unmatched).


'''
1. Why does an inner merge exclude unmatched records?
   An inner merge retains only records whose keys have matching values in both DataFrames.

2. Why does a left merge preserve customers without orders?
   A left merge retains every record from the left DataFrame and fills unmatched right-side columns with NaN.

3. What causes multiple rows for the same customer after merging?
   Repeated keys create multiple matching combinations between records in the two DataFrames.

4. What is the difference between left_on and right_on?
   left_on specifies the matching key column in the left DataFrame, while right_on specifies the matching key column in the right DataFrame.

5. When would you prefer merge() over concat()?
   Use merge() when combining related DataFrames based on matching keys, whereas concat() is generally used to stack or combine DataFrames along an axis.
'''