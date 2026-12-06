import numpy as np

# Challenge 1: Array Analysis
num = np.array([12, 24, 36, 48, 60, 72])

print(num.ndim)
print(num.shape)
print(num.size)
print(num[3])

average = np.sum(num) / num.size
print(average) # Or you could use np.mean(num)
print(np.mean(num))

# Challenge 2: Matrix Operations
matrix = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(matrix[0,])
print(matrix[0:, 2])
print(matrix[1, 1])
multiply = matrix*2
print(multiply)
print(np.sum(matrix))

#Challenge 3: Shape Transformation
num1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]) # Or you could simply use: np.arange(start, stop, step)
four_by_six = num1.reshape(4, 6)
three_by_eight = num1.reshape(3, 8)
three_d = num1.reshape(2, 3, 4)
print("Shapes:\n",f"4x6: {four_by_six.shape}\n3x8: {three_by_eight.shape}\n2x3x4: {three_d.shape}\n")
print("Dimensions:\n",f"4x6: {four_by_six.ndim}\n3x8: {three_by_eight.ndim}\n2x3x4: {three_d.ndim}\n")