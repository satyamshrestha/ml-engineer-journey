import pandas as pd

data = {
    "CustomerID": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
    "Age": ["24", "31", "unknown", "27", "45", "36", "29", "unknown", "40", "33"],
    "MonthlyFee": ["19.99", "29.99", "39.99", "unknown", "49.99",
                   "19.99", "29.99", "39.99", "unknown", "49.99"],
    "City": [" SEOUL", "busan ", "Seoul", " INCHEON ", "BUSAN",
             "daegu", "SEOUL ", "Incheon", " busan", "DAEGU "],
    "SignupDate": ["2023-02-15", "2024-05-20", "2023-08-10",
                   "2022-11-05", "2024-01-12", "2022-07-25",
                   "2023-12-18", "2024-03-09", "2022-09-14", "2023-06-30"],
    "Plan": ["Basic", "Premium", "Standard", "Basic", "Premium",
             "Standard", "Basic", "Premium", "Standard", "Basic"]
}

df = pd.DataFrame(data)

# Data Inspection
print(df)
print(df.dtypes)
df.info()
print("Columns that have correct dtype:\n")
print("Age:", pd.api.types.is_numeric_dtype(df["Age"]))
print("MonthlyFee:", pd.api.types.is_numeric_dtype(df["MonthlyFee"]))
print("City:", pd.api.types.is_object_dtype(df["City"]))
print("SignupDate:", pd.api.types.is_datetime64_dtype(df["SignupDate"]))
print("Plan:", pd.api.types.is_object_dtype(df["Plan"]))


# Numerical Transformation
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["MonthlyFee"] = pd.to_numeric(df["MonthlyFee"], errors="coerce")
print(df["Age"].isna().sum())
print(df["MonthlyFee"].isna().sum())


# Datetime Conversion
df["SignupDate"] = pd.to_datetime(df["SignupDate"])
df["SignupYear"] = df["SignupDate"].dt.year
df["SignupMonth"] = df["SignupDate"].dt.month
print(df)


# Text Cleaning
df["City"] = df["City"].str.strip()
df["City"] = df["City"].str.capitalize()
print(df["City"].unique())


# Categorical mapping
df["PlanCode"] = df["Plan"].map({
    "Basic": 0,
    "Standard": 1,
    "Premium": 2
})
print(df[["CustomerID", "Age", "MonthlyFee", "City", "SignupDate", "SignupYear", "SignupMonth", "Plan", "PlanCode"]])


# Final Inspection
print("Final DataFrame:\n", df)
print(df.dtypes)
print("Total no. of missing values are: ", df.isna().sum().sum())


'''

1. Why is MonthlyFee stored as a numerical type rather than a string?
   Numerical types allow mathematical operations such as addition, averaging, and statistical analysis on MonthlyFee values.

2. Why is converting SignupDate to datetime more useful than leaving it as a string?
   Datetime types support chronological operations, date filtering, and extraction of useful components such as year and month.

3. What happens if a value in Plan doesn't exist in your mapping dictionary?
   If a value has no matching key in the mapping dictionary, .map() assigns NaN to that value.

4. Why should we preserve the original Plan column after creating PlanCode?
   Preserving the original Plan column maintains interpretability and allows us to verify the encoded values against their original categories.

5. Why should we preserve the original Plan column after creating PlanCode?
   Data transformation ensures consistent data types and representations, making data suitable for analysis, feature engineering, and machine learning models.
'''