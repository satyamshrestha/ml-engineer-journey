import pandas as pd

data = {
    "StudentID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Alex", "Sam", "John", "Mike", "Sara", "Emma", "David", "Lily"],
    "Department": ["AI", "CS", "AI", "IT", "CS", "AI", "IT", "CS"],
    "Age": [22, 25, 21, 24, 23, 22, 26, 25],
    "Math": [85, 72, 91, 68, 95, 85, 78, 92],
    "Science": [90, 88, 76, 82, 91, 95, 85, 88]
}

df = pd.DataFrame(data)

# Sorting
print(df.sort_values(by="Math"))
print(df.sort_values(by="Science", ascending=False))
print(df.sort_values(by=["Department", "Math"], ascending=[True, False]))
df = df.set_index("StudentID")
print(df.sort_index(ascending=False))


# Top and Bottom Records
print(df.nlargest(3, "Math"))
print(df.nsmallest(2, "Science"))
print(df.nlargest(3, "Math")[["Name", "Department", "Math"]])
print(df.nlargest(2, "Age"))


# Ranking
df["Math_Rank"] = df["Math"].rank(ascending=False)
df["Science_Rank"] = df["Science"].rank(ascending=False)
print(df[["Name", "Math", "Math_Rank", "Science", "Science_Rank"]])
print(df[df.duplicated(subset="Math_Rank", keep=False)])


# Conceptual Questions
'''
1. What's the difference between sort_values() and sort_index()?
   sort_values() arranges records based on column values, whereas sort_index() arranges records based on their index labels.

2. Why does sort_values() return a sorted DataFrame without modifying the original by default?
   Because returning a separate sorted DataFrame preserves the original data's ordering and prevents unintended changes to the original object.

3. When is nlargest() more useful than sorting the entire DataFrame?
   When we only need a specific number of records with the highest values, as nlargest() retrieves the top N records directly.

4. What's the difference between sorting and ranking?
   Sorting rearranges records according to their values, whereas ranking assigns numerical positions to records based on their values.

5. Why might two students receive the same rank?
   Because students with identical values can share a rank, and Pandas assigns them the average of their corresponding ranking positions by default.
'''