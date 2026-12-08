import numpy as np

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
print("First three students and first two subjects:\n ", scores[0:3, 0:2])
print("Average of each students: ", np.mean(scores, axis=1))
print("Average of each subjects: ", np.mean(scores, axis=0))
print("Student with highest overall average: ", np.argmax(np.mean(scores, axis=1)))
print("Subject with highest overall average: ", np.argmax(np.mean(scores, axis=0)))
