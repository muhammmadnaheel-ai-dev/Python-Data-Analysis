# QUESTION 7. Sorting and Searching
#Create an array of 15 random integers. Perform:
#- Sorting using np.sort().
#- Get sorted indices using np.argsort().
#- Find unique values using np.unique().
#- Find the minimum and maximum index.
#- Search for a value using np.searchsorted().

import numpy as np

arr = np.random.randint(1, 100, 15)

print("Original Array:", arr)

# Sorting
sorted_arr = np.sort(arr)

print("Sorted Array:", sorted_arr)

# Sorted Indices
indices = np.argsort(arr)

print("Sorted Indices:", indices)

# Unique Values
unique_values = np.unique(arr)

print("Unique Values:", unique_values)

# Minimum Index
print("Minimum Index:", np.argmin(arr))

# Maximum Index
print("Maximum Index:", np.argmax(arr))

# Searching
position = np.searchsorted(sorted_arr, 50)

print("Search Position:", position)






# QUESTION 8. Advanced Statistics
#Create a 4x5 matrix of random integers. Calculate:
#- Mean and median along rows and columns.
#- 25th, 50th and 75th percentiles.
#- Standard deviation and variance.
#- Row-wise and column-wise maximum values.


import numpy as np

arr = np.random.randint(1, 101, (4, 5))

print("Matrix:")
print(arr)

# Mean
print("Row Mean:", np.mean(arr, axis=1))
print("Column Mean:", np.mean(arr, axis=0))

# Median
print("Row Median:", np.median(arr, axis=1))
print("Column Median:", np.median(arr, axis=0))

# Percentiles
print("25th Percentile:", np.percentile(arr, 25))
print("50th Percentile:", np.percentile(arr, 50))
print("75th Percentile:", np.percentile(arr, 75))

# Standard Deviation
print("Standard Deviation:", np.std(arr))

# Variance
print("Variance:", np.var(arr))

# Maximum
print("Row Maximum:", np.max(arr, axis=1))
print("Column Maximum:", np.max(arr, axis=0))



# Q9. Combined NumPy Challenge
#Create an array of 20 student marks and perform:
#- Calculate average, maximum and minimum marks.
#- Find passed and failed students.
#- Find marks greater than the class average.
#- Replace marks below 50 with 50 using np.clip().
#- Sort the final marks.
#- Find the indices of the highest and lowest marks.

import numpy as np

marks = np.random.randint(20, 101, 20)

print("Original Marks:", marks)

# Average
average = np.mean(marks)
print("Average:", average)

# Maximum and Minimum
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))

# Passed Students
passed = marks[marks >= 50]
print("Passed:", passed)

# Failed Students
failed = marks[marks < 50]
print("Failed:", failed)

# Above Class Average
above_average = marks[marks > average]
print("Above Average:", above_average)

# Replace Marks Below 50
final_marks = np.clip(marks, 50, 100)
print("Final Marks:", final_marks)

# Sorting
print("Sorted Marks:", np.sort(final_marks))

# Highest and Lowest Indices
print("Highest Index:", np.argmax(final_marks))
print("Lowest Index:", np.argmin(final_marks))






