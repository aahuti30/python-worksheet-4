import numpy as np

arr = np.arange(11, 23)  
print("Original 1D Array:", arr)

reshaped_arr = arr.reshape(3, 4)
print("\nReshaped 2D Array (3x4):\n", reshaped_arr)