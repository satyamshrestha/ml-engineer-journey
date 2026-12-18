import pandas as pd

data = {
    "CustomerID": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
    "Age": [22, 35, None, 28, 42, None, 31, 26, 150, 38],
    "City": ["Seoul", "Busan", "Seoul", None, "Incheon", "Busan", None, "Seoul", "Daegu", "Busan"],
    "Orders": [5, 12, 8, None, 20, 7, None, 15, 3, 10],
    "TotalSpent": [500, 1200, None, 800, 2500, 700, 900, None, 300, 1500],
    "Rating": [4, 5, 3, 4, None, 2, 5, None, 1, 4]
}

df = pd.DataFrame(data)

# Data Investigation
print(df.isna().sum())
print(df.isna().sum().sum())
print(df.loc[df["Age"].isna() == True])
print(df.columns[df.isna().any()])
print(df[(df["Age"] < 0) | (df["Age"] > 120)])
# Assuming rating is capped at 5
print(df[(df["Rating"] > 5) | (df["Rating"] < 0)])


# Data Cleaning Decisions
cdf = df.copy()
cdf.loc[cdf["Age"] > 120, "Age"] = None  # Mark the suspicious age as Nan initially
cdf["Age"] = cdf["Age"].fillna(cdf["Age"].median())  # Outlier so mean will be sensitive
cdf["City"] = cdf["City"].fillna(cdf["City"].mode()[0])   # Categorical Data
cdf["Orders"] = cdf["Orders"].fillna(cdf["Orders"].median())   # Orders should be whole number.
cdf["TotalSpent"] = cdf["TotalSpent"].fillna(cdf["TotalSpent"].mean())   # TotalSpent can be any positive number.
cdf["Rating"] = cdf["Rating"].fillna(cdf["Rating"].mean())    # Rating can be any positive number from 0-5.
print("Cleaned Dataset:\n", cdf)
if cdf.isna().sum().sum() == 0:
    print("No missing values found!")
else:
    print("Check for missing values!")
print(f"Original dataset's shape: {df.shape} and Cleaned dataset's shape: {cdf.shape}")
print("Original dataset: \n", df)


'''
1. Why did you choose your particular strategy for missing numerical values?
   Numerical missing values can be estimated using statistical measures such as mean or median, depending on the distribution and presence of outliers.
2. Why did you choose your particular strategy for missing categorical values?
   Used mode()[0] to replace with frequently occuring values because categorical values cannot be calculated numerically.
3. Why shouldn't we blindly replace suspicious values with the median?
   The median is resistant to extreme values, but replacing a suspicious value with the median without investigation can destroy valid information or hide data-quality problems.
4. Why should missing-data statistics be calculated using training data rather than the entire dataset when building an ML model?
   If we calculate the imputation mean using the entire dataset, information from the test set influences preprocessing.
   That means the model's training pipeline has indirectly accessed information from data it should not have seen.
   It is called data leakage.
'''