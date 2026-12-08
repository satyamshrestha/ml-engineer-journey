import numpy as np

num = np.array([
        [12, 24, 36, 48],
        [15, 30, 45, 60],
        [18, 36, 54, 72],
        [21, 42, 63, 84]
    ])

print("Dimension(s): ", num.ndim)
print("Shape: ", num.shape)
print("Total no. of elements: ", num.size)

#Indexing & Slicing
print(num[1, 2])
print(num[3, 3])
print(num[1,:])
print(num[:, 2])
print(num[:2,:])
print(num[:,2:])
print(num[1:3,1:3])
print(num[:, 1::2])

#Aggregation
print(np.sum(num))
print(np.mean(num))
print(np.min(num))
print(np.max(num))
print(np.sum(num, axis=0))
print(np.sum(num, axis=1))

#Practical Analysis
print("Average value of each row: ", np.mean(num, axis=1))
print("Average value of each column: ", np.mean(num, axis=0))
print("Row with the highest average: ", np.where(np.mean(num, axis=1) == np.max(np.mean(num, axis=1)))[0])  #Or you could use np.argmax(np.mean(num, axis=1)), it returns the first index of the maximum average.
print("Column with the highest average: ", np.where(np.mean(num, axis=0) == np.max(np.mean(num, axis=0)))[0])