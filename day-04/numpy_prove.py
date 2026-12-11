import numpy as np

employees = np.array([
    [101, 22, 45000, 2],
    [102, 35, 75000, 8],
    [103, 28, 60000, 5],
    [104, 42, 90000, 12],
    [105, 31, 52000, 4],
    [106, 25, 48000, 3],
    [107, 39, 85000, 10],
    [108, 29, 68000, 6]
])

salary_based = employees[:, 2] >= 70000
print("Employees earning atleast 70k:\n", employees[salary_based])
age_based = (employees[:, 1] >= 25) & (employees[:, 1] <= 35)
print("Employees between age 25-35:\n", employees[age_based])
condition1 = (employees[:, 3] >= 5) & (employees[:, 2] > 60000)
print("Employees with atleast 5 yrs of experience and salary above 60k:\n", employees[condition1])
condition2=(employees[:, 1] < 30) | (employees[:, 3] >= 10)
print("Employees below the age of 30 or having experience of atleast 10 yrs:\n", employees[condition2])


# Data Cleaning
temperatures = np.array([
    25, 28, -999, 31, 150, 27, -999, 29, 32, 200
])
valid_mask = (temperatures != -999) & (temperatures <= 100)
print("Valid Temperatures are:\n", temperatures[valid_mask])

replaced = np.where(valid_mask, temperatures, 0)
print("Replaced invalid:\n", replaced)

print("Mean of valid temperatures: ", np.mean(temperatures[valid_mask]))



'''
Q/A

1. What's the difference between Boolean Masking and Boolean Indexing?

   Boolean Masking is the process of creating a Boolean array by applying
   a condition to the original data. Boolean Indexing uses that Boolean
   mask to select elements or rows where the condition evaluates to True.

2. Why do we use & instead of and with NumPy arrays?

   Python's 'and' evaluates the truth value of entire expressions, whereas
   NumPy arrays contain multiple Boolean values. Using 'and' with an array
   creates ambiguity because Python cannot determine whether all or only
   some elements should be True.

   The '&' operator performs an element-wise AND operation, allowing us
   to combine conditions for individual array elements.

3. What's the difference between np.where() and Boolean Indexing?

   Boolean Indexing selects elements from an array based on a Boolean
   condition.

   np.where() performs element-wise conditional selection. It chooses
   one value when the condition is True and another when it is False,
   allowing us to create a new array with conditionally assigned values.

   Note: np.where() returns a new array and does not modify the original
   array in place.

4. Why is filtering important before training an ML model?

   Real-world datasets can contain missing values, duplicates, invalid
   values, and inconsistent records. These issues can negatively affect
   model training and evaluation.

   Filtering and preprocessing help identify and handle such issues,
   improving data quality and making the dataset more suitable for
   machine learning.
'''