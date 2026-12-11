"""
Challenge 1 — NumPy Broadcasting Shape Reasoning
Rule: Align dimensions from right to left (trailing dimensions first).
Two dimensions are compatible if they are equal OR one of them is 1.
Missing leading dimensions are treated as 1.
The resulting dimension is the maximum of the two aligned sizes.

Pairs:
1. (6, 1, 4) and (1, 3, 4)
   - Rightmost (axis -1): 4 vs 4 -> compatible -> 4
   - Middle    (axis -2): 1 vs 3 -> compatible -> 3
   - Leftmost  (axis -3): 6 vs 1 -> compatible -> 6
   - Resulting shape: (6, 3, 4)

2. (3, 1) and (5,)
   - Rightmost (axis -1): 1 vs 5 -> compatible -> 5
   - Leftmost  (axis -2): 3 vs 1 (implicit leading 1) -> compatible -> 3
   - Resulting shape: (3, 5)

3. (2, 4, 3) and (4, 1)
   - Rightmost (axis -1): 3 vs 1 -> compatible -> 3
   - Middle    (axis -2): 4 vs 4 -> compatible -> 4
   - Leftmost  (axis -3): 2 vs 1 (implicit leading 1) -> compatible -> 2
   - Resulting shape: (2, 4, 3)

4. (3, 2, 1) and (2, 5)
   - Rightmost (axis -1): 1 vs 5 -> compatible -> 5
   - Middle    (axis -2): 2 vs 2 -> compatible -> 2
   - Leftmost  (axis -3): 3 vs 1 (implicit leading 1) -> compatible -> 3
   - Resulting shape: (3, 2, 5)

5. (4, 3, 2) and (3, 2)
   - Rightmost (axis -1): 2 vs 2 -> compatible -> 2
   - Middle    (axis -2): 3 vs 3 -> compatible -> 3
   - Leftmost  (axis -3): 4 vs 1 (implicit leading 1) -> compatible -> 4
   - Resulting shape: (4, 3, 2)

Final verdict: All 5 pairs are broadcast-compatible.
"""

# Sensor Calibration Example
import numpy as np

# 4 rows (samples/time steps) x 3 columns (sensors/channels): shape (4, 3)
readings = np.array([
    [10, 20, 30],
    [15, 25, 35],
    [20, 30, 40],
    [25, 35, 45]
])

# Per-sensor offset across the 3 columns: shape (3,) -> aligns as (1, 3)
# Broadcasts down across all 4 rows when added to `readings`
sensor_offsets = np.array([1, 2, 3])

# Per-row/machine offset across the 4 rows: shape (4, 1)
# Broadcasts across all 3 columns when added to a (4, 3) array
machine_offsets = np.array([[10], [20], [30], [40]])

# Step 1: Add sensor offsets -> shape (4, 3) + (1, 3) = (4, 3)
step1_readings = readings + sensor_offsets
print("Sensor Offsets added:\n", step1_readings)

# Step 2: Add machine offsets -> shape (4, 3) + (4, 1) = (4, 3)
calibrated_readings = step1_readings + machine_offsets
print("Final Array:\n", calibrated_readings, "\nShape:", calibrated_readings.shape)


"""
Challenge 3 — Conceptual Q&A

1. Why does (3, 1) combined with (1, 4) produce (3, 4)?
   Aligning from the right: axis -1 compares 1 and 4 (max = 4), and axis -2
   compares 3 and 1 (max = 3). Both dimensions are compatible because each pair
   has equal sizes or a size of 1, producing a (3, 4) array without copying data.

2. Why are (3, 2) and (2, 3) incompatible for broadcasting?
   Aligning from the right: axis -1 compares 2 vs 3, and axis -2 compares 3 vs 2.
   Neither pair has equal dimensions nor a dimension of 1, so NumPy raises a
   ValueError for element-wise broadcasting. (Note: They CAN be multiplied with
   matrix multiplication `@` because inner dimensions match: (3, 2) @ (2, 3) -> (3, 3).)

3. What is the difference between broadcasting and matrix multiplication?
   Broadcasting stretches compatible shapes (size 1 or missing leading axes) to
   perform element-wise operations (+, -, *, /). Matrix multiplication (`@` /
   `np.matmul`) computes dot products between rows of the first matrix and columns
   of the second, following matrix inner-dimension rules.

4. Why is broadcasting useful in ML preprocessing?
   It lets you apply per-feature or per-sample adjustments—such as mean centering
   (`X - mean`) or feature scaling (`(X - mean) / std`)—across large datasets in
   fast, memory-efficient C-level loops without manually tiling or reshaping arrays.


Key Takeaways:
1. Array structure: understand axes/dimensions, shapes, and reshaping (.reshape /
   np.newaxis).
2. Array analysis: use indexing, slicing, reductions/aggregations, and `axis`
   arguments effectively.
3. Array computation: combine broadcasting with vectorization for clean, fast code.
4. Core concepts:
   a. Broadcasting: shape-alignment rule for element-wise operations on arrays of
      different compatible shapes.
   b. Vectorization: expressing operations over whole arrays at once rather than
      writing slow Python loops over individual elements.
"""
