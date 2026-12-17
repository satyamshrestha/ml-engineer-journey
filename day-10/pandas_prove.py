import pandas as pd

data = {
    "OrderID": [1001, 1002, 1003, 1004, 1005, 1006,
                1007, 1008, 1009, 1010, 1011, 1012],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor",
                "Laptop", "Mouse", "Keyboard", "Monitor",
                "Laptop", "Mouse", "Keyboard", "Monitor"],
    "Category": ["Electronics", "Accessories", "Accessories",
                 "Electronics", "Electronics", "Accessories",
                 "Accessories", "Electronics", "Electronics",
                 "Accessories", "Accessories", "Electronics"],
    "Region": ["Asia", "Europe", "Asia", "North America",
               "Europe", "Asia", "North America", "Asia",
               "North America", "Europe", "Asia", "Europe"],
    "UnitsSold": [5, 20, 15, 8, 3, 25, 10, 6, 4, 18, 12, 7],
    "Revenue": [6000, 500, 1125, 2800, 3600, 625,
                750, 2100, 4800, 450, 900, 2450],
    "Rating": [4.8, 4.2, 4.5, 4.7, 4.9, 4.3,
               4.4, 4.6, 4.7, 4.1, 4.6, 4.8]
}

df = pd.DataFrame(data)

# Basic Grouping
print(df.groupby("Category")["Revenue"].sum())
print(df.groupby("Region")["Revenue"].mean())
print(df.groupby("Category")["Revenue"].max())
print(df.groupby("Product")["UnitsSold"].sum())
print(df.groupby("Region")["OrderID"].count())


# Advanced Grouping
print(df.groupby("Category").agg({
    "Revenue": "sum",
    "Rating": "mean"
}))
print(df.groupby(["Region", "Category"])["Revenue"].sum())
print(df.groupby("Product")["UnitsSold"].mean())
condition = df.groupby("Region")["Revenue"].sum()
print(condition.idxmax())
condition = df.groupby("Category")["Rating"].mean()
print(condition.idxmax())


'''
1. Which category generates the most total revenue?
   Electronics
2. Which region contributes the most revenue?
   Asia
3. Which product has the highest total units sold?
   Mouse
4. Which category has the highest average customer rating?
   Electronics
5. Which region-category combination generates the most revenue?
   Asia-Electronics

Conceptual
1. Why is grouping useful for business intelligence and decision-making?
   Grouping organizes records into meaningful categories, allowing businesses to compare performance, identify trends, and make data-driven decisions.
2. Why can grouping by multiple columns reveal insights that grouping by one column might hide?
   Because grouping by multiple columns form group by the combination of those columns which reveals insights that a single column grouping might not be able to illustrate.
3. What is the difference between calculating total revenue and average revenue?
   Total revenue represents the sum of revenue across all records, whereas average revenue represents the revenue per record.
4. Why is aggregation important when dealing with large datasets?
   Because it gives us important insights and info like total, average, count of the dataset.
5. How could groupby() help prepare data for a machine learning model?
   groupby() can aggregate raw records into meaningful features, such as total purchases per customer or average sales per product, which can be used as inputs for machine learning models.
'''