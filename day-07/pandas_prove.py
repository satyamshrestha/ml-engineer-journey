import pandas as pd

# Sales Data Analysis
data = {
    "Product ID": [201, 202, 203, 204, 205, 206, 207, 208],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Tablet", "Webcam", "Smartphone"],
    "Categories": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Electronics"],
    "Units Sold": [5, 25, 15, 8, 12, 6, 20, 10],
    "Unit Price": [750, 20, 45, 220, 80, 400, 55, 600]
}
df = pd.DataFrame(data)
print(df.head(4))
print(df.tail(3))
print(df.shape, df.columns)
print("Total Units Sold: ", df["Units Sold"].sum())
print("Average unit price: ", df["Unit Price"].mean())
print("Highest unit price product: ", df.loc[df["Unit Price"].idxmax(), "Product"])
print("Lowest unit price product: ", df.loc[df["Unit Price"].idxmin(), "Product"])
df["Revenue"] = df["Units Sold"]*df["Unit Price"]
print("Total Revenue for each product:\n", df["Revenue"])


# Student Performance
scores = {
    "Student": ["Alex", "Sam", "John", "Mike", "Sara", "Emma"],
    "Mathematics": [85, 72, 91, 68, 95, 78],
    "Science": [90, 88, 76, 82, 91, 85],
    "Computer Science": [88, 95, 89, 74, 96, 88]
}
df = pd.DataFrame(scores)

print("Average score of each subject: ", df["Mathematics"].mean(), df["Science"].mean(), df["Computer Science"].mean())
print("Student with the highest Mathematics score: ", df.loc[df["Mathematics"].idxmax(), "Student"])
df["Average"] = (df["Computer Science"]+df["Mathematics"]+df["Science"])/3
print(df[["Student", "Average"]])
print("Student with the highest overall average: ", df.loc[df["Average"].idxmax(), "Student"])
print("Students whose Mathematics score is at least 80: \n", df.loc[df["Mathematics"]>=80, "Student"])


'''
1. What's the difference between a Series and a DataFrame?
   A Series is a one-dimensional labeled array, whereas a DataFrame is a two-dimensional labeled table consisting of rows and columns.

2. Why can different DataFrame columns have different data types?
   A DataFrame supports heterogeneous data, allowing each column to store values of different data types.

3. What's the difference between df["Name"] and df[["Name"]]?
   df["Name"] returns a Series, whereas df[["Name"]] returns a DataFrame containing that column.

4. Why is df.info() useful before analyzing a dataset?
   df.info() provides a structural overview of a DataFrame, including column names, data types, non-null counts, and memory usage.

5. Why is Pandas useful in an ML workflow?
   Pandas simplifies data loading, inspection, cleaning, transformation, and preparation before feeding data into ML models.
'''