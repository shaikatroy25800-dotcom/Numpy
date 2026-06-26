import numpy as np

print("=== 1. reshape() ===")
# Changes the layout of an array without changing its actual data.
# Note: The new shape must have the exact same total number of elements.
orig_arr = np.array([1, 2, 3, 4, 5, 6])
reshaped = orig_arr.reshape(2, 3) 
print("Reshaped to 2x3 matrix:\n", reshaped)
print("-" * 40)


print("\n=== 2. resize() ===")
# Changes the shape in-place. If the new size is larger, it repeats elements or fills with zeros.
arr_to_resize = np.array([1, 2, 3, 4])
arr_to_resize.resize((2, 3))  # Alters the array directly
print("Resized to 2x3 matrix (filled with zeros if larger):\n", arr_to_resize)
print("-" * 40)


print("\n=== 3. flatten() ===")
# Collapses a multi-dimensional array into a 1D array.
# CRITICAL: It creates a completely independent copy of the data.
matrix = np.array([[1, 2], [3, 4]])
flat = matrix.flatten()
print("Flattened 1D array:", flat)                 # Output: [1, 2, 3, 4]
print("-" * 40)


print("\n=== 4. ravel() ===")
# Also collapses a multi-dimensional array into a 1D array.
# CRITICAL: It returns a 'view' (reference). Modifying the raveled array changes the original!
rav = matrix.ravel()
print("Raveled 1D array:", rav)                     # Output: [1, 2, 3, 4]
print("-" * 40)


print("\n=== 5. T (Property) & transpose() ===")
# Flips the axes of an array (swaps rows and columns).
# '.T' is a quick shortcut, while 'transpose()' allows custom axis reordering.
sample_2d = np.array([[1, 2, 3], 
                      [4, 5, 6]])
print("Using .T shortcut:\n", sample_2d.T)
print("Using transpose() method:\n", sample_2d.transpose())
print("-" * 40)


print("\n=== 6. squeeze() ===")
# Removes dimensions that only have a length of 1 (single-dimensional entries).
nested_arr = np.array([[[10], [20], [30]]]) # Shape is (1, 3, 1)
squeezed = nested_arr.squeeze()
print("Shape before squeeze:", nested_arr.shape)   # Output: (1, 3, 1)
print("Squeezed array:", squeezed)                 # Output: [10, 20, 30]
print("Shape after squeeze:", squeezed.shape)       # Output: (3,)
print("-" * 40)


print("\n=== 7. expand_dims() ===")
# Inserts a new axis/dimension at a specified position.
base_arr = np.array([10, 20, 30]) # Shape is (3,)
expanded_row = np.expand_dims(base_arr, axis=0)
expanded_col = np.expand_dims(base_arr, axis=1)

print("Expanded as a row matrix (axis=0) shape:", expanded_row.shape) # Output: (1, 3)
print("Expanded as a column matrix (axis=1) shape:", expanded_col.shape) # Output: (3, 1)
print("-" * 40)