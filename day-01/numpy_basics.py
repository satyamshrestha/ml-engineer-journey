import numpy as np

num = np.array([5, 10, 15, 20, 25])
num2 = np.array([
        [10,20],
        [30,40],
        [50,60]
    ])

print("1D Array: ", num)
print("2D Array:\n", num2)
print(num.ndim, num2.ndim)
print(num.shape, num2.shape)
print(num.size, num2.size)
print(num.dtype, num2.dtype)
print(num[2])
print(num2[1, 0])

#Task 2 (Mathematical Operations)
add = num + 10
multiply = num*3
square = num**2
print(add, multiply, square)

#Task 3 (Array Reshaping)
new = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
three_by_four = new.reshape(3, 4)
two_by_six = new.reshape(2, 6)
print(three_by_four, two_by_six)