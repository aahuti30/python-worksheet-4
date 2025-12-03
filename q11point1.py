import numpy as np

# Robot positions at different time steps
positions = np.array([
    [0, 0],
    [2, 3],
    [4, 7],
    [7, 10],
    [10, 15]
])

# 11.1: Euclidean distance between first and last position
start = positions[0]
end = positions[-1]
distance = np.linalg.norm(end - start)
print("Euclidean distance (first to last):", distance)

# 11.2: Total distance traveled (step by step)
steps = np.diff(positions, axis=0)
step_distances = np.linalg.norm(steps, axis=1)
total_distance = np.sum(step_distances)
print("Total distance traveled:", total_distance)