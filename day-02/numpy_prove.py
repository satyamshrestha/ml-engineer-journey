import numpy as np

#Dataset investigation
scores = np.array([
    [85, 90, 78],
    [72, 88, 95],
    [91, 76, 89],
    [68, 82, 74]
])

print("Shape: ", scores.shape)
print("Dimensions: ", scores.ndim)
print("Total number of elements: ", scores.size)
print("Second Students scores: ", scores[1, :])
print("Scores in third subject: ", scores[:, 2])
print("First three students and first two subjects:\n ", scores[0:3, 0:2])
print("Average of each students: ", np.mean(scores, axis=1))
print("Average of each subjects: ", np.mean(scores, axis=0))
print("Student with highest overall average: ", np.argmax(np.mean(scores, axis=1)))
print("Subject with highest overall average: ", np.argmax(np.mean(scores, axis=0)))


#Matrix Analysis
data = np.array([
    [10, 20, 30, 40],
    [15, 25, 35, 45],
    [20, 30, 40, 50],
    [25, 35, 45, 55]
])

print("Bottom right 2x2 matrix:\n", data[2:, 2:])
print("First and third columns:\n", data[0:, 0::2])
print("Reversed Rows:\n", data[::-1,])
print("Sum of each rows: ", np.sum(data, axis=1))
print("Maximum value of each column: ", np.max(data, axis=0))
print("Standard Deviation of each row: ", np.std(data, axis=1))
print("Row with the highest sum: ", np.argmax(np.sum(data, axis=1)))