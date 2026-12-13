import numpy as np

# E-commerce dataset integration
customer_info = np.array([
    [101, 22],
    [102, 35],
    [103, 28],
    [104, 42],
    [105, 31],
    [106, 25]
])

purchase_info = np.array([
    [4500, 3],
    [7500, 8],
    [6000, 5],
    [9000, 12],
    [5200, 4],
    [4800, 3]
])
concatenated = np.concatenate((customer_info, purchase_info), axis=1)
print("Concatenated array:\n", concatenated)
print("Concatenated array's shape: ", concatenated.shape)
print("Customer IDs:\n", concatenated[:, 0])
print("Purchase info:\n", concatenated[:, 2:])
print("Average spending: ", np.mean(concatenated[:, 2]))


# Dataset splitting and recombination
students = np.array([
    [101, 85, 90],
    [102, 72, 88],
    [103, 91, 76],
    [104, 68, 82],
    [105, 95, 91],
    [106, 78, 85],
    [107, 88, 92],
    [108, 92, 95]
])
first, second = np.split(students, 2)
print("Two equal groups:\n", first, second)
print("Scores of 1st group(no IDs):\n", first[:, 1:])
print("Scores of 2nd group(no IDs):\n", second[:, 1:])
recombined = np.vstack((first, second))
print("Recombined:\n", recombined)
print("Check: ", np.array_equal(recombined, students))


"""
1. What is the difference between np.concatenate() and np.stack()?

   np.concatenate() joins arrays along an existing axis. The arrays must
   have matching dimensions except along the axis being joined.

   np.stack() joins arrays along a new axis. All input arrays must have
   exactly the same shape.

2. Why must dimensions match appropriately when concatenating arrays?

   When concatenating arrays, all dimensions except the joining axis
   must have the same size. NumPy does not automatically create or
   remove elements to make incompatible dimensions fit.

3. What is the difference between np.split(data, 3) and np.split(data, [2, 4])?

   np.split(data, 3) divides an array into three equal sections.
   The array's size along the selected axis must be divisible by 3.

   np.split(data, [2, 4]) splits the array at specific boundary
   positions, producing sections from index 0 to 2, 2 to 4,
   and 4 to the end. These sections do not have to be equal in size.

4. In a real ML pipeline, why might we split a dataset into smaller batches?

   Batching allows a model to process smaller groups of samples
   instead of loading the entire dataset into memory at once.

   This helps manage memory usage and allows the model to update
   its parameters iteratively during training.

   Dataset partitioning into training, validation, and test sets
   is a separate process used to train and evaluate models.

5. If two datasets have shapes (4, 3) and (5, 3), which concatenation
   axis is valid, and why?

   axis=0 is valid because the dimensions along axis 1 match (3).
   Concatenating along axis 0 joins the rows, producing a resulting
   shape of (9, 3).

   axis=1 is invalid because the dimensions along axis 0 do not match
   (4 and 5).
"""