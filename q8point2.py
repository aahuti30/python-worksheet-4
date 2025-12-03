import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

mul_result = np.dot(A, B)  
print("Matrix Multiplication (A × B):\n", mul_result)

transpose_A = A.T
print("\nTranspose of Matrix A:\n", transpose_A)