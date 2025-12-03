import numpy as np

A = np.array([[2, 1, 3],
              [0, 5, 6],
              [7, 8, 9]])

print("Matrix A:\n", A)

det_A = np.linalg.det(A)
print("\nDeterminant of A:", det_A)

if det_A != 0:
    inv_A = np.linalg.inv(A)
    print("\nInverse of A:\n", inv_A)
else:
    print("\nMatrix A is singular; inverse does not exist.")

eigenvalues, eigenvectors = np.linalg.eig(A)
print("\nEigenvalues of A:", eigenvalues)
print("\nEigenvectors of A:\n", eigenvectors)