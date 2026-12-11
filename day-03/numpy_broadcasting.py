import numpy as np

# ---------------------------------------------------------------------------
# Task 1: Adding a 1D adjustment vector to a 2D array via broadcasting
# ---------------------------------------------------------------------------
measurements = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
adjustments = np.array([1, 2, 3])

# measurements has shape (3, 3) and adjustments has shape (3,).
# Aligning from the right: adjustments is treated as (1, 3).
# Trailing axis: 3 vs 3 -> matches (3).
# Leading axis:  3 vs 1 -> 1 stretches to match 3 -> result shape (3, 3).
result_add = measurements + adjustments
print(f"Original:\n{measurements}\n{adjustments}\nResult:\n{result_add}\n")


# ---------------------------------------------------------------------------
# Task 2: Generating a 2D grid from a column and a row using broadcasting
# ---------------------------------------------------------------------------
column = np.array([[10], [20], [30]])  # Shape (3, 1)
row = np.array([1, 2, 3, 4])          # Shape (4,) -> aligned on the right as (1, 4)

# NumPy compares dimensions right-to-left and picks the larger size on each axis:
# - Axis 1 (rightmost): max(1, 4) = 4
# - Axis 0 (leftmost):  max(3, 1) = 3
# Resulting shape is (3, 4), where each entry is column[i] * row[j].
multiply = column * row
print("Result:\n", multiply)
print("Shape:\n", multiply.shape)
print()


# ---------------------------------------------------------------------------
# Task 3: Column-wise standardization (z-score normalization)
# ---------------------------------------------------------------------------
data = np.array([
    [10, 200, 30],
    [20, 300, 50],
    [30, 400, 70],
    [40, 500, 90]
])

# axis=0 collapses rows and computes statistics per column -> shape (3,)
col_mean = np.mean(data, axis=0)
col_std = np.std(data, axis=0)

# Both (3,) vectors broadcast across (4, 3) along axis 0 during subtraction and division
centered = data - col_mean
normalized = centered / col_std

print("Mean of each column:\n", col_mean)
print("Standard Deviation of each column:\n", col_std)
print("Column mean subtracted from original:\n", centered)
print("Normalized Array:\n", normalized)
print()


# ---------------------------------------------------------------------------
# Task 4: Broadcasting compatibility test (aligned right-to-left)
# Rule: Two dimensions are compatible if they are equal or one of them is 1.
# ---------------------------------------------------------------------------
# Pair 1: (4, 3) and (3,) -> aligned as (4, 3) and (1, 3)
#   Right (3 vs 3): 3 | Left (4 vs 1): 4 -> Compatible, shape (4, 3)
#
# Pair 2: (5, 1) and (1, 4)
#   Right (1 vs 4): 4 | Left (5 vs 1): 5 -> Compatible, shape (5, 4)
#
# Pair 3: (3, 2) and (2, 3)
#   Right (2 vs 3): incompatible (neither is 1 and 2 != 3) -> Not possible
#
# Pair 4: (2, 3, 4) and (3, 4) -> aligned as (2, 3, 4) and (1, 3, 4)
#   Right (4 vs 4): 4 | Middle (3 vs 3): 3 | Left (2 vs 1): 2 -> Compatible, shape (2, 3, 4)
#
# Pair 5: (4, 1, 3) and (2, 3) -> aligned as (4, 1, 3) and (1, 2, 3)
#   Right (3 vs 3): 3 | Middle (1 vs 2): 2 | Left (4 vs 1): 4 -> Compatible, shape (4, 2, 3)
