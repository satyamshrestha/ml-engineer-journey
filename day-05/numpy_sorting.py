import numpy as np

students = np.array([
    [101, 85, 90, 78],
    [102, 72, 88, 95],
    [103, 91, 76, 89],
    [104, 68, 82, 74],
    [105, 95, 91, 96],
    [106, 85, 90, 78],
    [107, 78, 85, 88],
    [108, 92, 95, 91]
])

# Task 1: Sorting
print("Mathematics Score sorted in ascending order:\n", np.sort(students, axis=0)[:, 1])
print("Science Scores sorted in descending order:\n", np.sort(students, axis=0)[:, 2][::-1])
print("All three subjects score in asc order:\n", np.sort(students[:, 1:], axis=1))
asc_maths_idx = np.argsort(students[:, 1])
print("Entire data by Mathematics Score sorted in asc order with student IDs attached to the original score:\n", students[asc_maths_idx])


# Task 2: Ranking with argsort
print("Indices that would sort Maths score in asc order:\n", asc_maths_idx)
print("The corresponding student IDs are:\n", students[asc_maths_idx][:, 0])
des_maths_idx = np.argsort(students[:, 1])[::-1]
print("Indices that would sort Maths score in des order:\n", des_maths_idx)
print("ID of Highest Maths Scorer: ", students[np.argsort(students[:, 1])[-1]][0])


# Task 3: Searching
idx = np.where(students[:, 1] >= 90)
print("Indices of students with maths score at least 90: ", idx)
print("The corresponding student IDs are: ", students[:, 0][idx])
print("Index of highest Science score: ", np.argmax(students[:, 2]))
print("Index of lowest Computer Science score: ", np.argmin(students[:, 3]))

# Task 4: Unique values
print("Unique Mathematics Scores: ", np.unique(students[:, 1]))
print("Unique Science Scores: ", np.unique(students[:, 2]))
print("Unique Mathematics Scores: ", np.unique(students[:, 1], return_counts = True))
values, counts = np.unique(students[:, 1], return_counts=True)
duplicates = values[counts > 1]
print("Duplicate Mathematics scores:", duplicates)


# Conceptual Understanding
"""
1. What's the difference between np.sort() and np.argsort()?
   np.sort() returns the sorted values, whereas np.argsort() returns
   the indices that would arrange the original values in sorted order.

2. Why is argsort() useful when sorting a dataset containing IDs and other information?
   argsort() provides the original positions of elements in sorted order.
   Using those indices to reorder complete rows preserves the relationship
   between IDs and their associated information.

3. What's the difference between argmax() and max()?
   argmax() returns the index of the maximum value, whereas max()
   returns the maximum value itself.

4. How can np.unique() help identify duplicate values?
   np.unique() returns distinct values in sorted order.
   With return_counts=True, it also returns the occurrence count
   of each value. Counts greater than 1 identify duplicates.

5. Why should we preserve the relationship between student IDs and their scores?
   Sorting scores independently can associate a student's ID with
   another student's score. Sorting complete records preserves
   the integrity of the original data.
"""