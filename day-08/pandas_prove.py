import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma", "Frank", "Grace", "Henry"],
    "Department": ["Engineering", "HR", "Engineering", "Finance", "HR", "Engineering", "Finance", "Engineering"],
    "Age": [25, 32, 29, 41, 27, 35, 30, 24],
    "Salary": [65000, 48000, 72000, 85000, 52000, 90000, 78000, 58000]
}
df = pd.DataFrame(data, index=["E101", "E102", "E103", "E104", "E105", "E106", "E107", "E108"])
print(df.loc["E103"])
print(df.iloc[3])
print(df.loc[df["Department"]=="Engineering", ["Name", "Salary"]])
print(df.loc[(df["Age"] >= 25) & (df["Age"] <= 35)])
print(df.loc[(df["Department"] == "Engineering") & (df["Salary"] >=  65000)])
print(df.loc[(df["Salary"] <  60000) | (df["Age"] > 35)])
print(df.loc[df["Salary"].idxmax()])
print(df.loc[df["Salary"].drop(df["Salary"].idxmax()).idxmax()])

# Data Selection and Analysis
print(df.loc[df["Age"].idxmin()])
print(df.loc[df["Salary"].idxmax(), ["Name", "Department", "Salary"]])
print(df.loc[df["Salary"] > df["Salary"].mean()])
print(df.iloc[0:3, 0:2])


'''
1. What's the difference between selecting rows using a column condition and selecting them using index labels?
   Column-condition selection filters rows based on values that satisfy a specified condition, whereas index-label selection retrieves rows identified by specific labels.

2. Why can loc accept Boolean conditions?
   Because Boolean conditions generate a Boolean mask aligned with the DataFrame's index, allowing loc to select rows corresponding to True values.

3. Why might iloc be more convenient when the exact row position matters but the index label is unknown?
   Because iloc selects rows using zero-based integer positions, regardless of their index labels.

4. Can changing a DataFrame's index affect the results of loc? Explain.
   Yes, because loc relies on index labels rather than integer positions. Changing the index labels affects label-based selection, whereas reordering rows changes their positions and therefore affects iloc results.

5. Why is selecting relevant columns alongside filtering useful when preparing ML datasets?
   Because it removes unnecessary data, retains relevant features, and produces a focused dataset for machine learning.
'''