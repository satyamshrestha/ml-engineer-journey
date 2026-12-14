import pandas as pd

temperatures = pd.Series(
    [24, 27, 30, 22, 26, 29],
    index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
)
print(temperatures)
print(temperatures["Wed"])
print(temperatures.mean(), temperatures.max(), temperatures.min())


data = {
    "StudentID": [101, 102, 103, 104, 105, 106],
    "Name": ["Alex", "Sam", "John", "Mike", "Sara", "Emma"],
    "Age": [22, 25, 28, 21, 23, 24],
    "Mathematics": [85, 72, 91, 68, 95, 78],
    "Science": [90, 88, 76, 82, 91, 85]
}

df = pd.DataFrame(data)
print(df)
print(df.shape, df.columns)
print(df["Name"])
print(df[["Mathematics", "Science"]])
print(df[:3])
print(df[4:])
print(df.dtypes)
print(df.info())
print(df.describe())