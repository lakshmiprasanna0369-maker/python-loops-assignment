import numpy as np
import time

# Task 1: Temperature Data
temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32
print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)
avg_fahrenheit = round(np.mean(temps_fahrenheit), 1)
print("Average Fahrenheit:", avg_fahrenheit)

# Task 2: Shape & Statistics
scores = np.array([76, 85, 90, 88, 92, 95, 79, 84, 87, 91, 89, 93])
print("\nShape:", scores.shape)
print("Total elements:", scores.size)
print("Highest score:", np.max(scores))
print("Lowest score:", np.min(scores))
score_range = np.max(scores) - np.min(scores)
print("Range:", score_range)

# Task 3: Performance Comparison
numpy_array = np.arange(1, 50001)
python_list = list(range(1, 50001))
start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
numpy_time = time.time() - start_numpy
start_python = time.time()
python_sum = sum(python_list)
python_time = time.time() - start_python
print("\nNumPy sum:", numpy_sum)
print("Python sum:", python_sum)
print("NumPy time: {:.4f} seconds".format(numpy_time))
print("Python time: {:.4f} seconds".format(python_time))
if numpy_time == 0:
    speed_difference = "Very Fast (Time too small to measure)"
else:
    speed_difference = round(python_time / numpy_time, 1)

print("NumPy is", speed_difference, "x faster")