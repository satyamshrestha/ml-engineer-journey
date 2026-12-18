import pandas as pd

data = {
    "CustomerID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Age": [25, None, 31, 29, None, 35, 28, 40],
    "City": ["Seoul", "Busan", None, "Seoul", "Incheon", None, "Busan", "Seoul"],
    "AnnualSpend": [1200, 1500, None, 900, 2000, None, 1700, 1100],
    "Satisfaction": [4, 5, 3, None, 4, 5, None, 4]
}

df = pd.DataFrame(data)

# Inspect missing data
print(df)
print(df.isna())
print(df.isna().sum())
print(df.isna().sum().sum())
print(df.notna())


# Remove missing data
print(df.dropna(axis=0).shape)
print(df.dropna(axis=1).shape)
print(df.dropna(subset=["AnnualSpend"]).shape)

# Fill missing data
cdf = df.copy()
cdf["Age"] = df["Age"].fillna(df["Age"].median())
cdf["AnnualSpend"] = df["AnnualSpend"].fillna(df["AnnualSpend"].mean())
cdf["Satisfaction"] = df["Satisfaction"].fillna(df["Satisfaction"].median())
cdf["City"] = df["City"].fillna(df["City"].mode()[0])
print("Cleaned Dataset:\n", cdf)

temperatures = pd.DataFrame({
    "Date": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    "Temperature": [22, None, 24, None, 27, None]
})

temp_df = temperatures
print("Forward filling:\n", temp_df["Temperature"].ffill())
print("Backward filling:\n", temp_df["Temperature"].bfill())


'''
1. Why shouldn't missing values automatically be replaced with zero?
   Missing data represents unknown information, not necessarily zero.
2. When might dropping rows be preferable to filling missing values?
   If the missing records are not systematically different from the remaining records.   
3. Why can the median be more suitable than the mean when data contains extreme outliers?
   The unusually high value(Outlier) pulls the mean upward. The median, however, is the middle value after sorting. An extreme value at the end doesn't pull that middle position toward itself making it resistant towards extreme outliers.
4. Why does forward filling make more sense for time-series data than for an unordered customer dataset?
   Forward filling uses the previous valid observation, which is meaningful in chronological data but not in unordered datasets as in such datasets previous row might have entirely unrelated customer record.
'''