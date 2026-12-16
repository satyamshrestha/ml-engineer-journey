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