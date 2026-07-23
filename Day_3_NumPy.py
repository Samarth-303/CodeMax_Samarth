import numpy as np

print("========== NumPy Basics ==========\n")

# Creating Arrays
array1 = np.array([10, 20, 30, 40, 50])
array2 = np.array([1, 2, 3, 4, 5])

print("Array 1:", array1)
print("Array 2:", array2)

# Array Information
print("\nArray Shape:", array1.shape)
print("Array Size:", array1.size)
print("Array Data Type:", array1.dtype)

# Mathematical Operations
print("\n========== Mathematical Operations ==========")

print("Addition:", array1 + array2)
print("Subtraction:", array1 - array2)
print("Multiplication:", array1 * array2)
print("Division:", array1 / array2)

# Scalar Operations
print("\n========== Scalar Operations ==========")

print("Array + 10:", array1 + 10)
print("Array × 2:", array1 * 2)

# Statistical Functions
print("\n========== Statistical Functions ==========")

print("Sum:", np.sum(array1))
print("Mean:", np.mean(array1))
print("Maximum:", np.max(array1))
print("Minimum:", np.min(array1))
print("Standard Deviation:", np.std(array1))

# 2D Array
print("\n========== 2D Array ==========")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(matrix)

# Matrix Operations
print("\nTranspose:")
print(matrix.T)

print("\nReshape Array:")
reshaped = array1.reshape(5, 1)
print(reshaped)

print("\n========== Program Completed ==========")