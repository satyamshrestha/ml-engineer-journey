import numpy as np

# Combine records (Concatenation)
student_ids = np.array([
    [101],
    [102],
    [103],
    [104],
    [105]
])

scores = np.array([
    [85, 90, 78],
    [72, 88, 95],
    [91, 76, 89],
    [68, 82, 74],
    [95, 91, 96]
])

single = np.concatenate((student_ids, scores), axis=1)
print("One 2D dataset:\n", single)
print("Shape and Dimensions:\n", single.shape, single.ndim)
print("IDs:\n", single[:, 0])
print("Scores:\n", single[:, 1:])


# Stacking arrays (h and vstacks)
morning = np.array([
    [20, 25, 30],
    [22, 27, 32]
])

evening = np.array([
    [24, 29, 34],
    [23, 28, 33]
])

vertical = np.vstack((morning, evening))
horizontal = np.hstack((morning, evening))
print("Vertically stacked:\n", vertical)
print("Horizontally stacked:\n", horizontal)
print("Shape of vertically stacked: ", vertical.shape, "Shape of horizontally stacked:\n", horizontal.shape)
# Between vstack and hstack the only difference is that the arrays were concatenated by rows in vertical and columns by horizontal similar to changing axis to 0 and 1 in np.concatenate.


# Split a dataset
data = np.array([
    [101, 85, 90],
    [102, 72, 88],
    [103, 91, 76],
    [104, 68, 82],
    [105, 95, 91],
    [106, 78, 85]
])

first, second, third = np.split(data, 3)
print("Dataset in 3 equal sections:\n", first, "\n", second, "\n", third)
print("Shape of each sections: ", first.shape, second.shape, third.shape)
at_0, at_2, at_4 = np.split(data, [2, 4])
print("The array splitted at pos 2: \n", at_2)
print("The array splitted at pos 4: \n", at_4)
print("All three sections: \n", at_0, at_2, at_4)


# Understanding Application
'''
dataset_a = np.array([
    [1, 10],
    [2, 20],
    [3, 30]
])

dataset_b = np.array([
    [4, 40],
    [5, 50],
    [6, 60]
])

Without executing anything first, predict the resulting shapes of:
1. np.concatenate((dataset_a, dataset_b), axis=0)
   (6, 2)
2. np.concatenate((dataset_a, dataset_b), axis=1)
   (3, 4)
3. np.vstack((dataset_a, dataset_b))
   (6, 2)
4. np.hstack((dataset_a, dataset_b))
   (3, 4)
'''