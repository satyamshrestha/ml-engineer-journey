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

#Indexing
print(num[0, 1])
print(num[3, 3])
print(num[1,:])
print(num[:, 2])
print(num[:2,:])
print(num[:,2:])
print(num[1:3,1:3])
print(num[:, 1::2])

