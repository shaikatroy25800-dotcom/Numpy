import numpy as np

print("=== 1. AGGREGATION & REDUCTION ===")
print("👉 Task of Aggregation & Reduction: Collapsing or crushing values in an array down into descriptive statistics.")
print("👉 Core Rule: These functions take multiple elements across the array and compress them into smaller summaries.")
print("-" * 40)

# Setup a clean 2D array for statistical calculations
# Shape is (2, 3) -> 2 rows, 3 columns
matrix = np.array([[1, 2, 3], 
                   [4, 5, 6]])


# --- sum() ---
print("\n--- sum() ---")
print("👉 What it does: Adds up all elements in the array.")
print("Total Sum (all elements):", np.sum(matrix))


# --- min() / max() ---
print("\n--- min() / max() ---")
print("👉 What it does: Finds the smallest (minimum) or largest (maximum) value in the array.")
print("Minimum value:", np.min(matrix))
print("Maximum value:", np.max(matrix))


# --- mean() / std() ---
print("\n--- mean() / std() ---")
print("👉 What it does: Computes the arithmetic average (mean) and standard deviation (std) of the elements.")
print("Mean average:", np.mean(matrix))
print("Standard Deviation:", np.std(matrix))


# --- var() ---
print("\n--- var() ---")
print("👉 What it does: Calculates the variance (how spread out the numbers are from the mean).")
print("Variance:", np.var(matrix))


# --- cumsum() ---
print("\n--- cumsum() ---")
print("👉 What it does: Computes the cumulative running total of elements.")
# For a 2D array without an axis, it flattens it automatically to compute the running sum
print("Cumulative sum (flattened run):", np.cumsum(matrix)) 


# --- prod() ---
print("\n--- prod() ---")
print("👉 What it does: Multiplies all elements together to get the product.")
print("Product of all numbers (1*2*3*4*5*6):", np.prod(matrix))


# --- axis param ---
print("\n--- axis param (Axis Parameter) ---")
print("👉 What it does: Tells NumPy whether to compress across rows (axis=0) or across columns (axis=1).")
print("👉 Axis 0 rule: Collapses vertically down the rows. It looks at columns.")
print("👉 Axis 1 rule: Collapses horizontally across the columns. It looks at rows.")

print("Sum down the rows (axis=0):", np.sum(matrix, axis=0)) # Result: [1+4, 2+5, 3+6]
print("Sum across columns (axis=1):", np.sum(matrix, axis=1)) # Result: [1+2+3, 4+5+6]


# --- keepdims ---
print("\n--- keepdims (Keep Dimensions) ---")
print("👉 What it does: Prevents an aggregation function from dropping dimensions. It preserves a 2D matrix shape instead of flattening into a 1D vector.")

normal_sum = np.sum(matrix, axis=1)
keepdims_sum = np.sum(matrix, axis=1, keepdims=True)

print("Without keepdims shape:", normal_sum.shape)      # Output: (2,)
print("With keepdims=True shape:", keepdims_sum.shape)  # Output: (2, 1) -> Still a valid 2D matrix!
print("With keepdims=True output:\n", keepdims_sum)
print("=" * 40)