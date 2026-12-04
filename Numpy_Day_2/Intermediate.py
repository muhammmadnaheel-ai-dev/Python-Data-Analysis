# QUestion 4. Aggregation and Axis
#Create a 3x3 matrix containing numbers from 1 to 9. Calculate:
#- Total sum
#- Row-wise sum
#- Column-wise sum
#- Row-wise average
#- Column-wise maximum



import numpy as np

arr = np.arange(1, 10).reshape(3, 3)

print("Matrix:")
print(arr)

print("Total Sum:", np.sum(arr))

print("Row-wise Sum:")
print(np.sum(arr, axis=1))

print("Column-wise Sum:")
print(np.sum(arr, axis=0))

print("Row-wise Average:")
print(np.mean(arr, axis=1))

print("Column-wise Maximum:")
print(np.max(arr, axis=0))




# Q5. Broadcasting
#Create a 3x3 matrix and a 1D array containing three numbers.
# Add them using broadcasting. Also perform multiplication using broadcasting.


matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

arr = np.array([1, 2, 3])

print("Original Matrix:")
print(matrix)

print("Addition:")
print(matrix + arr)

print("Multiplication:")
print(matrix * arr)


#QUestion 6. Conditional and Logical Operations
#Create an array of 15 student marks. Use Boolean indexing, np.where() and logical operations to:
#- Find students who passed (marks >= 50).
#- Find students with marks between 50 and 80.
#- Replace marks below 50 with "Fail" using np.where().

import numpy as np

marks = np.array([
    35, 45, 55, 65, 75,
    85, 95, 40, 60, 70,
    80, 30, 50, 90, 25
])

# Boolean Indexing
passed = marks[marks >= 50]

print("Passed Students:", passed)

# Logical Operations
condition = np.logical_and(
    marks >= 50,
    marks <= 80
)

print("Marks Between 50 and 80:", marks[condition])

# np.where()
result = np.where(marks >= 50, "Pass", "Fail")

print("Student Results:", result)






