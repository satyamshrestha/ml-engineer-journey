import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Employee': [
        'Alex', 'Sarah', 'John', 'Emma',
        'David', 'Lisa', 'Michael', 'Sophia',
        'James', 'Olivia', 'Daniel', 'Ryan'
    ],
    'Department': [
        'Engineering', 'Sales', 'Engineering', 'Marketing',
        'Engineering', 'Sales', 'Marketing', 'Engineering',
        'Sales', 'Marketing', 'Engineering', 'Sales'
    ],
    'Experience': [2, 3, 5, 4, 7, 6, 8, 10, 9, 5, 12, 4],
    'Salary (₩M)': [
        3.0, 3.2, 4.5, 3.8, 5.2, 4.3,
        5.5, 6.5, 5.8, 4.0, 8.0, 25.0
    ]
}

df = pd.DataFrame(data)

# Univariate Analysis
print(df["Department"].value_counts())
print(df["Salary (₩M)"].mean(), df["Salary (₩M)"].median())
print(df["Salary (₩M)"].quantile([0.25, 0.50, 0.75])) # 0.5 is median so we can do df["Salary (₩M)"].median()


# Bivariate Analysis
print(df[["Experience", "Salary (₩M)"]].corr())
# The correlation is 0.001007 this is almost 0 so we can say that experience and Salary have no linear relationship. Furthermore, it is evident by the dataset that even a 4-years of experienced employee earns 25 million won but a 12 years experienced employee earns 8M. With this we can interpret by common sense as well that they are not related.


df["Salary (₩M)"].hist()
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (₩M)")
plt.ylabel("Frequency")
plt.show()
# Hence, it is right-skewed.


'''
1. Engineering has the highest employee count,
   with 5 employees out of 12.

2. Salary is strongly right-skewed because Ryan's
   unusually high salary of 25M pulls the mean upward.

3. Experience and salary have almost zero linear
   correlation (0.001) when all observations are included.
   Without the extreme salary observation, the correlation
   becomes strongly positive (0.985).
'''