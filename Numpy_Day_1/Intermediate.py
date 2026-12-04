import numpy as np

# Question 4 Create an array from 1 to 20. Reshape it into a 4x5 matrix, then convert it into a 1D array using flatten() and ravel().


arr = np.arange(1, 21)

matrix = arr.reshape(4, 5)

print("4x5 Matrix:")
print(matrix)

flat_arr = matrix.flatten()
ravel_arr = matrix.ravel()

print("Flatten:", flat_arr)
print("Ravel:", ravel_arr)


# Question 5 Create an array of 10 student marks. Calculate average, maximum and minimum marks. Also extract marks greater than or equal to 50.

import numpy as np

marks = np.array([45, 67, 89, 32, 76,55, 90, 48, 81, 60])

average = np.mean(marks)
maximum = np.max(marks)
minimum = np.min(marks)

passed = marks[marks >= 50]

print("All Marks:", marks)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Passed Marks:", passed)




# Questio 6 Create a 3x3 matrix and demonstrate transpose, swapaxes() and moveaxis().

import numpy as np

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Original:")
print(matrix)

print("Transpose:")
print(matrix.T)

print("Swap Axes:")
print(np.swapaxes(matrix, 0, 1))

# Move axis example
arr_3d = np.zeros((2, 3, 4))

result = np.moveaxis(arr_3d, 0, 2)

print("Original 3D Shape:", arr_3d.shape)
print("Moved Shape:", result.shape)




