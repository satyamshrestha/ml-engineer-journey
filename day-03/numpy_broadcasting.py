import numpy as np

measurements = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
adjustments = np.array([1, 2, 3])
print(f"Original:\n{measurements}\n{adjustments}\nResult:\n{measurements + adjustments}")
# Broadcasting works here because measurements has (3, 3) and adjustments has (1, 3). Writing right to left, rightmost dimension matches and leftmost has 1 so it is compatible.


# Generating 2D array using Broadcasting
column = np.array([[10], [20], [30]])
row = np.array([1, 2, 3, 4])
multiply = column*row
print("Result:\n", multiply)
print("Shape:\n", multiply.shape)
# Because column's shape is (3,1) and row's shape is (1, 4) so as far as I'm concerned in such condition where internal dimensions are 1 then the resulting matrix's shape will be (leftmost of first matrix x rightmost of second matrix).


# Normalize measurements
data = np.array([
    [10, 200, 30],
    [20, 300, 50],
    [30, 400, 70],
    [40, 500, 90]
])
print("Mean of each column:\n", np.mean(data, axis=0))
print("Standard Deviation of each column:\n", np.std(data, axis=0))
print("Column mean subtracted from original:\n", data-np.mean(data, axis=0))
print("Normalized Array:\n", (data-np.mean(data, axis=0))/np.std(data, axis=0))


# Task 4 — Broadcasting compatibility test
# For each pair, determine whether broadcasting is possible. If possible, determine the resulting shape.
# Array A	Array B
# (4, 3)	(3,)
# (5, 1)	(1, 4)
# (3, 2)	(2, 3)
# (2, 3, 4)	(3, 4)
# (4, 1, 3)	(2, 3)

# Write your conclusions as comments in your Python file.
# rightmost     middle       left      result
# 3,3             --         4,1       possible, (4,3)
# 1,4             --         5,1       possible (5, 4)
# 2,3             --         3,2       not possible
# 4,4            3,3         2,1       possible (2, 3, 4)
# 3,3            1,2         4,1       possible (4,2,3)