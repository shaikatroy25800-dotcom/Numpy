import numpy as np

# Setup baseline arrays for practice
a = np.array([1, 2])
b = np.array([3, 4])

matrix_A = np.array([[1, 2], 
                     [3, 4]])
matrix_B = np.array([[5, 6], 
                     [7, 8]])

print("=== 1. JOINING METHODS ===")
print("👉 Task of Joining: Combining multiple arrays together into a single array.")
print("-" * 40)

# --- concatenate() ---
print("\n--- concatenate() ---")
print("👉 What it does: Joins a sequence of arrays along an EXISTING axis (0 for rows, 1 for columns).")
print("👉 Requirement: The arrays must have the exact same shape, except in the dimension being concatenated.")
concat_row = np.concatenate((matrix_A, matrix_B), axis=0) # Stack vertically
concat_col = np.concatenate((matrix_A, matrix_B), axis=1) # Stack horizontally
print("Result (axis=0):\n", concat_row)
print("Result (axis=1):\n", concat_col)


# --- stack() ---
print("\n--- stack() ---")
print("👉 What it does: Joins arrays along a BRAND NEW axis, which increases the dimensionality (e.g., combining 1D arrays into a 2D array).")
stacked_0 = np.stack((a, b), axis=0) # Creates a 2D array where each array is a row
stacked_1 = np.stack((a, b), axis=1) # Creates a 2D array where each array is a column
print("Result (axis=0):\n", stacked_0) 
print("Result (axis=1):\n", stacked_1)


# --- vstack() ---
print("\n--- vstack() ---")
print("👉 What it does: Stacks arrays vertically (row-wise). It is a shortcut for concatenate along axis=0.")
print("Result:\n", np.vstack((a, b)))


# --- hstack() ---
print("\n--- hstack() ---")
print("👉 What it does: Stacks arrays horizontally (column-wise). It is a shortcut for concatenate along axis=1.")
print("Result:", np.hstack((a, b)))


# --- dstack() ---
print("\n--- dstack() ---")
print("👉 What it does: Stacks arrays depth-wise along the third axis (axis=2). It turns 2D matrices into a 3D block.")
print("Result:\n", np.dstack((matrix_A, matrix_B)))
print("=" * 40)


print("\n=== 2. SPLITTING METHODS ===")
print("👉 Task of Splitting: Breaking a single array down into multiple smaller sub-arrays.")
print("-" * 40)

# Setup a larger base matrix for splitting
large_matrix = np.array([[10, 20, 30, 40],
                         [50, 60, 70, 80],
                         [90, 100, 110, 120]])

# --- split() ---
print("\n--- split() ---")
print("👉 What it does: Divides an array into multiple sub-arrays along a specified axis.")
print("👉 Requirement: The array must be able to divide equally into the number of sections specified.")
split_parts = np.split(large_matrix, 2, axis=1)
print("Result (2 parts along columns):\nPart 1:\n", split_parts[0], "\nPart 2:\n", split_parts[1])


# --- vsplit() ---
print("\n--- vsplit() ---")
print("👉 What it does: Splits an array vertically (row-wise) into horizontal sections. Shortcut for split with axis=0.")
v_parts = np.vsplit(large_matrix, 3)
print("Result (into 3 row blocks):\nFirst Row block:", v_parts[0])


# --- hsplit() ---
print("\n--- hsplit() ---")
print("👉 What it does: Splits an array horizontally (column-wise) into vertical sections. Shortcut for split with axis=1.")
h_parts = np.hsplit(large_matrix, 2)
print("Result (into 2 column blocks):\nLeft Block:\n", h_parts[0])
print("=" * 40)