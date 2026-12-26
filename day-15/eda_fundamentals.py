import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Employee": ["Alex", "Sarah", "John", "Emma", "David", "Lisa",
                 "Michael", "Sophia", "James", "Olivia", "Daniel", "Ryan"],
    "Department": ["Engineering", "Sales", "Engineering", "Marketing",
                   "Engineering", "Sales", "Marketing", "Engineering",
                   "Sales", "Marketing", "Engineering", "Sales"],
    "Experience": [2, 3, 5, 4, 7, 6, 8, 10, 9, 5, 12, 4],
    "Salary (₩M)": [3.0, 3.2, 4.5, 3.8, 5.2, 4.3, 5.5, 6.5, 5.8, 4.0, 8.0, 25.0],
    "Satisfaction": ["High", "Medium", "High", "Medium", "High", "Low",
                     "High", "High", "Medium", "Low", "High", "Low"]
}

df = pd.DataFrame(data)
# Dataset Inspection
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
df.info()
print(df.describe())


# Variable classification
'''
Employee = Nominal Categorical
Department = Nominal Categorical
Experience = Discrete Numerical
Salary = Continuous Numerical
Satisfaction = Ordinal Categorical
'''


# Univariate Investigation
print(df["Department"].value_counts())
print(df["Salary (₩M)"].mean(), df["Salary (₩M)"].median())
print(df["Experience"].mean(), df["Experience"].median())
'''
Engineering employees are the most whereas Marketing are the least.
Mean Salary is 6.56M KRW and median is 4.85M KRW. The gap is due to the unusually high 25M KRW which pulls the mean upwards. If average salary were to be determined, median would preferably the go-to option here.
The mean and median experience are relatively close, suggesting less asymmetry than the salary data, but the distribution should be examined before drawing a conclusion.
Most of the employees are Highly Satisfied.
'''

# Analysis Classification
print(df[["Experience", "Salary (₩M)"]].corr())
print(df[["Department", "Satisfaction"]])
print(df[["Experience", "Department", "Salary (₩M)"]])

'''
Salary Distribution = Univariate Analysis
Experience compared with Salary = Bivariate Analysis
Department compared with Satisfaction = Bivariate Analysis
Experience, Department, and Salary considered together = Multivariate Analysis
'''


# Initial Findings
df["Salary (₩M)"].hist()
plt.xlabel("Salary in Million KRW")
plt.ylabel("Number of Employees")
plt.show()
df["Experience"].hist()
plt.xlabel("Experience (in years)")
plt.ylabel("Number of Employees")
plt.show()
print(df.groupby(["Department"])["Salary (₩M)"].mean())
'''
Experience and Salary do not have any relation cause the most experienced employee with 12 yrs of experience earns less than 4 years of exprienced employee.
Despite having most number of employees in Engineering Department it earns less than Sales because one employee in Sales Department earns 25M which pulls Sales Department's Salary mean upwards.
Salary is right-skewed. 
Experience is has two peaks. 
The comparison is that Sales are not much satisfied not even a single "high" satisfaction employee whilst Engineering employees are all highly satisfied not even a single "medium" or "low" satisfaction and Marketing is simply okay with 3 employees all falling in distinct high medium and low category.
'''