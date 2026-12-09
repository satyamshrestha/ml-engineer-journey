'''
Challenge 1 — Shape reasoning
Determine compatibility and resulting shapes. Show alignment for every pair.
1. (6,1,4) and (1,3,4)
2. (3,1) and (5,)
3. (2,4,3) and (4,1)
4. (3,2,1) and (2,5)
5. (4,3,2) and (3,2)
Solution:
  Rightmost   Middle    Leftmost   Resulting shape
1.  4,4        1,3        6,1         (6,3,4)
2.  1,5        --         3,1         (3,5)
3.  3,1        4,4        2,1         (2,4,3)
4.  1,5        2,2        3,1         (3,2,5)
5.  2,2        3,3        4,1         (4,3,2)
Final verdict: All compatible!
'''


# Sensor Calibration
import numpy as np
readings = np.array([
    [10, 20, 30],
    [15, 25, 35],
    [20, 30, 40],
    [25, 35, 45]
])

sensor_offsets = np.array([1, 2, 3])
machine_offsets = np.array([[10], [20], [30], [40]])

print("Sensor Offsets added:\n", readings+sensor_offsets)
calibrated_readings = (readings+sensor_offsets)+machine_offsets
print("Final Array:\n", calibrated_readings, "\nShape:", calibrated_readings.shape)



'''
Challenge 3:
1. Why does (3,1) combined with (1,4) produce (3,4)?
Each aligned dimension contributes the larger size when the dimensions are compatible (equal or one is 1).

2. Why are (3,2) and (2,3) incompatible?
Because their corresponding dimensions are neither equal nor 1, making them incompatible for element-wise operations through broadcasting.

3. What's the difference between broadcasting and matrix multiplication?
Broadcasting enables element-wise operations between compatible arrays of different shapes, whereas matrix multiplication computes dot products between rows and columns to produce a new matrix.

4. Why is broadcasting useful in ML preprocessing?
Broadcasting enables efficient operations such as subtracting feature means and dividing by standard deviations across entire datasets without manually repeating values or resizing arrays.



Key Takeaway:
1. Array structure: dimensions, shapes and reshaping.
2. Array analysis: indexing, slicing, aggregation and axes.
3. Array computation: broadcasting and vectorization.
4. a. Broadcasting is a compatibility mechanism for element-wise operations.
   b. Vectorization is the technique of expressing operations over entire arrays rather than writing explicit element-by-element loops.
'''