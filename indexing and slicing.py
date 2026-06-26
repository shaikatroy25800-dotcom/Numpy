import numpy as np

print("=== 1. Setup & Basic Indexing ===")
# Create a 1D and a 2D array
arr_1d = np.array([10, 20, 30, 40, 50])
arr_2d = np.array([[1, 2, 3], 
                   [4, 5, 6], 
                   [7, 8, 9]])

print("First element of 1D array:", arr_1d[0])                 # Output: 10
print("Specific element from 2D array (Row 1, Col 2):", arr_2d[1, 2]) # Output: 6
print("-" * 40)


print("\n=== 2. Slicing [a:b:step] ===")
# [start:stop:step] format
print("Slice from index 1 to 3:", arr_1d[1:4])                # Output: [20, 30, 40]
print("Slice with a step of 2:", arr_1d[0:5:2])               # Output: [10, 30, 50]
print("Sub-grid from 2D array (first 2 rows & 2 cols):\n", arr_2d[0:2, 0:2])
print("-" * 40)


print("\n=== 3. Fancy Indexing ===")
# Passing a list of specific indices
select_indices = [0, 2, 4]
print("Elements at specific indices:", arr_1d[select_indices]) # Output: [10, 30, 50]
print("Rows 0 and 2 from 2D array:\n", arr_2d[[0, 2]])
print("-" * 40)


print("\n=== 4. Boolean Indexing ===")
# Filtering based on a condition
condition = arr_1d > 25
print("Condition mask (True/False):", condition) 
print("Elements greater than 25:", arr_1d[condition])          # Output: [30, 40, 50]
print("-" * 40)


print("\n=== 5. np.newaxis ===")
# Increasing the dimension or axis of an array
col_vector = arr_1d[:, np.newaxis] # Converts 1D array (5,) to 2D column vector (5, 1)
print("Column vector with new dimension:\n", col_vector)
print("-" * 40)


print("\n=== 6. Ellipsis (...) ===")
# Selecting all remaining dimensions of a multi-dimensional array at once
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# arr_3d[..., 0] means all rows and columns, but only index 0 of the last dimension
print("Slice of 3D array using Ellipsis:\n", arr_3d[..., 0])
print("-" * 40)


print("\n=== 7. np.ix_() ===")
# Creating a cross-product mesh to select specific rows and columns
# This selects the intersection of Rows [0, 2] and Columns [0, 2]
print("Corner elements selected using np.ix_:\n", arr_2d[np.ix_([0, 2], [0, 2])])
print("-" * 40)