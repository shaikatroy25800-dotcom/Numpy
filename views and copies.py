import numpy as np

print("=== 1. UNIVERSAL FUNCTIONS (UFUNCS) ===")
print("👉 Task of ufuncs: Performing fast, element-wise mathematical operations on entire arrays.")
print("👉 Core Rule: Instead of using loops, ufuncs leverage vectorization to compute values simultaneously.")
print("-" * 40)

# Setup basic arrays for element-wise practice
x = np.array([1, 2, 3, 4])
y = np.array([5, 6, 7, 8])
angles = np.array([0, np.pi/2, np.pi]) # 0, 90, and 180 degrees in radians

# --- add / subtract ---
print("\n--- add / subtract ---")
print("👉 What it does: Computes element-wise addition or subtraction between two arrays.")

print("Addition (x + y):", np.add(x, y))          # Or simply: x + y
print("Subtraction (y - x):", np.subtract(y, x))    # Or simply: y - x


# --- multiply / divide ---
print("\n--- multiply / divide ---")
print("👉 What it does: Multiplies or divides arrays element by element.")

print("Multiplication (x * y):", np.multiply(x, y))
print("Division (y / x):", np.divide(y, x))


# --- power / mod ---
print("\n--- power / mod ---")
print("👉 What it does: Raises elements to a power or finds the remainder (modulus) of division.")

print("Power (x to the power of 2):", np.power(x, 2))
print("Modulus (y mod 3):", np.mod(y, 3))


# --- sin / cos / tan ---
print("\n--- sin / cos / tan ---")
print("👉 What it does: Computes standard trigonometric functions element-wise (expects angles in radians).")

print("Sine of values:", np.sin(angles))
print("Cosine of values:", np.cos(angles))


# --- exp / log ---
print("\n--- exp / log ---")
print("👉 What it does: Calculates the exponential ($e^x$) and the natural logarithm ($\ln(x)$) for all elements.")

print("Exponential (e^x):", np.exp(x))
print("Natural Log (ln(x)):", np.log(x))


# --- sqrt / abs ---
print("\n--- sqrt / abs ---")
print("👉 What it does: Computes the square root and the absolute (positive) value of elements.")

negative_data = np.array([-4, -9, 16])
print("Absolute values:", np.abs(negative_data))
print("Square root of positive values:", np.sqrt(x))


# --- np.frompyfunc() ---
print("\n--- np.frompyfunc() ---")
print("👉 What it does: Converts any standard Python function into a vectorized ufunc so it can run element-wise on arrays.")

# Let's create a custom Python function
def my_custom_logic(val):
    if val % 2 == 0:
        return val * 10
    else:
        return val + 100

# Arguments: (function, number of inputs, number of outputs)
my_vectorized_func = np.frompyfunc(my_custom_logic, 1, 1)

test_array = np.array([1, 2, 3, 4])
print("Custom ufunc result:", my_vectorized_func(test_array))
print("=" * 40)