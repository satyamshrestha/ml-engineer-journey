import pandas as pd

data = {
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma",
             "Frank", "Grace", "Henry", "Ivy", "Jack"],
    "Department": ["Engineering", "HR", "Engineering", "Finance", "HR",
                   "Engineering", "Finance", "Engineering", "HR", "Finance"],
    "Age": [25, 32, 29, 41, 27, 35, 30, 24, 28, 38],
    "Salary": [65000, 48000, 72000, 85000, 52000,
               90000, 78000, 58000, 55000, 82000],
    "Experience": [2, 7, 5, 15, 3, 10, 8, 1, 4, 12]
}

df = pd.DataFrame(data)
print(df.groupby("Department")["Salary"].mean())
print(df.groupby("Department")["Salary"].sum())
print(df.groupby("Department")["Salary"].max())
print(df.groupby("Department")["Salary"].min())
print(df.groupby("Department")["EmployeeID"].count())


# Multiple aggregations
print(df.groupby("Department")["Salary"].agg(["mean", "max", "min", "sum"]))
print(df.groupby("Department").agg({
    "Age": "mean",
    "Experience": "max"
}))
print(df.groupby(["Department", "Age"])["Salary"].mean())

# Analysis
condition = df.groupby(["Department"])["Salary"].mean()
print(condition.idxmax())
condition = df.groupby("Department")["Salary"].sum()
print(condition.idxmax())
condition = df.groupby("Department")["EmployeeID"].count()
print(condition.idxmax())
print(df.groupby(["Department"])["Experience"].mean())
print(df.groupby(["Department"]).agg({
    "EmployeeID": "size",
    "Salary": "mean",
    "Experience": "mean"
}))


'''
1. Explain the split-apply-combine process.
   - Split: divide records into groups.
   - Apply: perform calculations on each group.
   - Combine: collect the results into one output.
2. Why is groupby() useful when analyzing large datasets?
   groupby() organizes records into groups based on shared values, allowing us to independently analyze each group using aggregation operations.
3. What's the difference between count() and size()?
   count() counts the non-null values whereas size() counts the number of rows.
4. Why would you use agg() instead of calling separate aggregation operations?
   Because it helps us perform multiple aggregations in one go without needing to operate turn by turn.
5. What changes when grouping by multiple columns?
   Groups are formed from the combination of those columns.
'''