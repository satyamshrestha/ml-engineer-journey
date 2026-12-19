import pandas as pd

data = {
    "CustomerID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Age": ["25", "30", "unknown", "22", "35", "28", "unknown", "40"],
    "Spending": ["1200.50", "850.00", "950.75", "unknown", "2000.00", "750.50", "1100.00", "1600.00"],
    "City": [" Seoul ", "BUSAN", "seoul", "Incheon ", "BUSAN", " seoul", "Daegu", "busan"],
    "JoinDate": [
        "2024-01-15", "2023-06-20", "2024-03-10", "2022-11-05",
        "2023-09-12", "2024-05-25", "2022-07-18", "2023-12-01"
    ],
    "Department": ["AI", "CS", "IT", "AI", "CS", "IT", "AI", "CS"]
}
   
df = pd.DataFrame(data)

# Inspect data types
print(df)
print(df.dtypes)
print(pd.api.types.is_numeric_dtype(df["Age"]))
print(pd.api.types.is_numeric_dtype(df["Spending"]))
print(pd.api.types.is_object_dtype(df["City"]))
print(pd.api.types.is_datetime64_dtype(df["JoinDate"]))
print(pd.api.types.is_object_dtype(df["Department"]))
df.info()


# Numerical Conversion
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Spending"] = pd.to_numeric(df["Spending"], errors="coerce")
print(df.dtypes)
print(df["Age"].isna().sum())
print(df["Spending"].isna().sum())


# Date Transformation
df["JoinDate"] = pd.to_datetime(df["JoinDate"])
df["JoinYear"] = df["JoinDate"].dt.year
df["JoinMonth"] = df["JoinDate"].dt.month
print(df)


# Text Cleaning
df["City"] = df["City"].str.strip()
df["City"] = df["City"].str.lower()
print(df["City"].unique())


# Categorical Mapping
df["DepartmentCode"] = df["Department"].map({
    "AI": 0,
    "CS": 1,
    "IT": 2
})
print(df[["CustomerID", "Age", "Spending", "City", "JoinDate", "JoinYear", "JoinMonth", "Department", "DepartmentCode"]]) # If you want to reorder in the df itself then, df = df[["CustomerID", "Age", "Spending", "City", "JoinDate", "JoinYear", "JoinMonth", "Department", "DepartmentCode"]] and just print df. 