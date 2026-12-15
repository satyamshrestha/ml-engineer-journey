import pandas as pd

data = {
    "Student": ["Alex", "Sam", "John", "Mike", "Sara", "Emma"],
    "Age": [22, 25, 28, 21, 23, 24],
    "Mathematics": [85, 72, 91, 68, 95, 78],
    "Science": [90, 88, 76, 82, 91, 85],
    "Computer Science": [88, 95, 89, 74, 96, 88]
}

df = pd.DataFrame(
    data,
    index=["S101", "S102", "S103", "S104", "S105", "S106"]
)

# Basic loc selection
print(df.loc["S101"])
print(df.loc[df["Student"]=="John", ["Student", "Mathematics"]])
print(df.loc[df["Student"]=="Sara", ["Student", "Science"]])
print(df.loc["S101":"S104"])
print(df.loc["S102":"S106":2, ["Student", "Age"]])

# Basic iloc selection
print(df.iloc[0])
print(df.iloc[2])
print(df.iloc[1,3])
print(df.iloc[0:3])
print(df.iloc[3:])
print(df.iloc[0:4, 0:3])

# Conditional selection using loc
condition = df["Mathematics"]>=80
print(df.loc[condition, ["Student", "Mathematics"]])
print(df.loc[df["Age"]>=23])
print(df.loc[(df["Mathematics"] >= 80) & (df["Science"] >= 85)])
print(df.loc[(df["Mathematics"] < 80) | (df["Computer Science"] >= 95)])

# Understanding Application
print(df["Mathematics"].idxmax())
print(df.loc[df["Mathematics"].idxmax()])
print(df["Science"].idxmin())
print(df.loc[df["Computer Science"] > 90, ["Student", "Mathematics", "Science", "Computer Science"]])