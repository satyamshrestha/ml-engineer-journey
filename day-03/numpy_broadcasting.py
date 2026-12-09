import numpy as np

measurements = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
adjustments = np.array([1, 2, 3])
print(f"Original:\n{measurements}\n{adjustments}\nResult:\n{measurements + adjustments}")

# Generating 2D array using Broadcasting
column = np.array([[10], [20], [30]])
row = np.array([1, 2, 3, 4])
multiply = column*row
print("Result:\n", multiply)
print("Shape:\n", multiply.shape)
