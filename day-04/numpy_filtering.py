import numpy as np

# Basic Boolean filtering
students = np.array([
    [101, 85, 90, 78],
    [102, 45, 60, 55],
    [103, 92, 88, 95],
    [104, 35, 40, 50],
    [105, 75, 82, 80],
    [106, 55, 48, 65],
    [107, 98, 95, 93],
    [108, 62, 70, 58]
])

maths = students[:, 1] >= 70
print(maths, "\n", students[maths])

# AND condition
condition = maths & (students[:, 2] >= 80)
print(condition)
print("Students with at 70 in Maths and 80 in Science: \n", students[condition])

# OR condition
condition = (students[:, 1] < 50) | (students[:, 3] >= 90)
print(condition)
print("Students with below 50 in Maths or atleast 90 in Computer Science: \n", students[condition])

# Conditional Classification
classified = np.where(students[:, 1] >= 80, "Excellent", "Needs Improvement")
print("Students result based on Mathematics score:\n", students[:,0], classified)

# Practical Data Cleaning
scores = np.array([85, 92, -1, 76, 88, -1, 95, 60])
valid = scores[scores!=-1]
cleaned = np.where(scores[:]==-1, 0, scores)
print("Valid Scores: ", valid)
print("Clean Scores: ", cleaned)
print("Mean of valid scores: ", np.mean(valid))