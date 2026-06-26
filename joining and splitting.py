import numpy as np

print("=== 1. VIEWS & COPIES ===")
print("👉 Task of Views & Copies: Managing how memory is allocated when duplicating or slicing arrays.")
print("👉 Core Rule: A 'View' points to the same memory location, while a 'Copy' creates a completely separate location in memory.")
print("-" * 40)
print("\n"*3)


# --- view() ---
print("\n--- view() ---")
print("👉 What it does: Creates a new array object that looks at the EXACT SAME data as the original array.")
print("👉 Side Effect: If you change a value in the view, it WILL modify the original array automatically.")

original = np.array([10, 20, 30, 40])
arr_view = original.view()

# Let's modify the view
arr_view[0] = 99
print("Modified View:", arr_view)
print("Original Array (Affected by View change):", original)
print("\n"*3)

# --- copy() ---
print("\n--- copy() ---")
print("👉 What it does: Creates a deep, completely independent copy of the array and its data in a new memory address.")
print("👉 Side Effect: Modifying the copy will have absolutely NO effect on the original array.")

original_parent = np.array([1, 2, 3, 4])
arr_copy = original_parent.copy()

# Let's modify the copy
arr_copy[0] = 777
print("Modified Copy:", arr_copy)
print("Original Array (Safe from Copy change):", original_parent)
print("\n"*3)

# --- base attribute ---
print("\n--- base attribute ---")
print("👉 What it does: Checks if an array owns its data. If it's a view, '.base' returns the original array. If it's a copy/original, it returns 'None'.")

print("View's base (points to original):", arr_view.base)
print("Copy's base (owns its data, so None):", arr_copy.base)


# --- memory sharing & np.shares_memory() ---
print("\n--- memory sharing & np.shares_memory() ---")
print("👉 What it does: A function that explicitly evaluates whether two separate array handles intersect at the same memory blocks.")

print("Do original and view share memory?", np.shares_memory(original, arr_view)) # Output: True
print("Do original and copy share memory?", np.shares_memory(original_parent, arr_copy)) # Output: False
print("=" * 40)
print("\n"*3)