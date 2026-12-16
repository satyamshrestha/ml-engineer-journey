import pandas as pd

data = {
    "ProductID": [201, 202, 203, 204, 205, 206, 207, 208],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor",
                "Headphones", "Webcam", "Speaker", "Tablet"],
    "Category": ["Electronics", "Accessories", "Accessories",
                 "Electronics", "Accessories", "Electronics",
                 "Accessories", "Electronics"],
    "Price": [1200, 25, 75, 350, 100, 80, 150, 500],
    "UnitsSold": [15, 120, 80, 30, 60, 45, 35, 20],
    "Rating": [4.8, 4.2, 4.5, 4.7, 4.6, 4.1, 4.3, 4.8]
}

df = pd.DataFrame(data)

print(df.sort_values(by="Price", ascending=False))
print(df.sort_values(by=["Category", "UnitsSold"], ascending=[True, False]))
print(df.nlargest(3, "Price"))
print(df.nsmallest(2, "Rating"))
print(df.nlargest(3, "UnitsSold")[["Product", "Category", "UnitsSold"]])
print(df.nlargest(2, "Rating"))


df["Price_Rank"] = df["Price"].rank(ascending=False)
df["Sales_Rank"] = df["UnitsSold"].rank(ascending=False)
df["Rating_Rank"] = df["Rating"].rank(ascending=False)
print(df[["Product", "Price", "Price_Rank", "UnitsSold", "Sales_Rank", "Rating", "Rating_Rank"]])
print(df[df.duplicated("Rating_Rank", keep=False)])
print(df[df.duplicated("Price_Rank", keep=False)])


'''
1. Why is sorting by multiple columns useful when analyzing real-world datasets?
   Because it organizes records using primary and secondary criteria, making comparisons and analysis easier.

2. Why might nlargest() be preferable to sort_values() when retrieving only a few top records?
   Because nlargest() directly retrieves the specified number of records with the highest values without requiring a complete sorted result.

3. If two products have identical ratings, how does Pandas rank them by default?
   Pandas assigns tied values the average of their ranking positions, using the default method="average".

4. What's the difference between duplicated(keep="first") and duplicated(keep=False)?
   keep="first" marks subsequent occurrences as duplicates, whereas keep=False marks every occurrence of a duplicated value.

5. Can ranking a column change the original values in that column? Explain.
   No, ranking returns a new Series without modifying the original column unless the result is explicitly assigned back to it.
'''