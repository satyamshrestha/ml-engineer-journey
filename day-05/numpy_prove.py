import numpy as np

# Product Ranking
products = np.array([
    [201, 450, 35],
    [202, 700, 20],
    [203, 300, 50],
    [204, 900, 15],
    [205, 450, 40],
    [206, 600, 25],
    [207, 700, 30],
    [208, 350, 45]
])

print("Price in asc order:\n", np.sort(products[:, 1]))
print("Price in des order other all preserved:\n", products[np.argsort(products[:, 1])[::-1]])
asc_units = np.argsort(products[:, 2])
print("Indices that would sort products in ascending order:\n", asc_units)
prod_condition = np.where(products[:, 1] >= 600)
print("Product IDs with price at least 600:\n", products[prod_condition][:, 0])


# Dataset analysis
scores = np.array([
    [85, 90, 85],
    [72, 88, 95],
    [91, 76, 89],
    [68, 82, 74],
    [95, 91, 96],
    [85, 90, 78],
    [78, 85, 88],
    [92, 95, 91]
])

print("Unique Mathematics Scores:", np.unique(scores[:, 0]))
print("Unique Mathematics Scores and Occurrence Count:", np.unique(scores[:, 0], return_counts=True))
values, counts = np.unique(scores[:, 0], return_counts=True)
dups = values[counts>1]
print("Duplicate Mathematic Scores: ", dups)

indices = np.argmax(scores, axis=0)
print("Maximum score indices:", indices)
print("Maximum scores:", scores[indices, np.arange(scores.shape[1])])
print("Indices of Lowest Score in each subject: ", np.argmin(scores, axis=0))


# Conceptual Understanding
'''
1. Why does argsort() return indices instead of sorted values?
   argsort() returns the original positions of values in sorted order. These indices help us rearrange data while keeping related fields together.

2. When would you use np.unique() with return_counts=True in real-world data analysis?
   It is used to count how often each unique value appears in a dataset, such as counting categories, labels, or repeated values.

3. Why is sorting each row with axis=1 different from sorting the entire dataset by a particular column?
   axis=1 sorts values within each row independently. Sorting by a column rearranges entire rows based on that column while keeping each row's data together.

4. What happens when multiple elements have the same value during sorting?
   Equal values appear together in the sorted output. However, their original order is not always preserved. A stable sorting algorithm keeps equal elements in their original order.
'''