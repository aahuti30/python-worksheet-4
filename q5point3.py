import numpy as np

arr2d = np.arange(10, 26).reshape(4, 4)
print("Original Array:\n", arr2d)

arr2d[0, :] = 0
print("\nArray after replacing first row with zeros:\n", arr2d)