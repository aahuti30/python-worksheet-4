import numpy as np

arr2d = np.arange(10, 26).reshape(4, 4)
print("Original Array:\n", arr2d)

second_row = arr2d[1, :]
print("\nSecond Row:", second_row)

last_column = arr2d[:, -1]
print("Last Column:", last_column)