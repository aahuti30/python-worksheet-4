import numpy as np

arr = np.random.randint(10, 61, size=15)
print("Array:", arr)

mean_val = np.mean(arr)
median_val = np.median(arr)
std_val = np.std(arr)

print("\nMean:", mean_val)
print("Median:", median_val)
print("Standard Deviation:", std_val)