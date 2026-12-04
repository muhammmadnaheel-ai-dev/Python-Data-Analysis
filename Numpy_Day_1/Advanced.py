import numpy as np


# Questiion 7 Create an array and demonstrate data type conversion using astype(). Also compare copy() and view() using np.shares_memory().


import numpy as np

arr = np.array([10.5, 20.5, 30.5])

# Type conversion
int_arr = arr.astype(int)

print("Original:", arr)
print("Converted:", int_arr)

# Copy
copy_arr = arr.copy()

# View
view_arr = arr.view()

print("Copy Shares Memory:",
      np.shares_memory(arr, copy_arr))

print("View Shares Memory:",
      np.shares_memory(arr, view_arr))

# Modify view
view_arr[0] = 100

print("Original After View Change:", arr)
print("Copy:", copy_arr)




# Question 8 Create a 3D NumPy array. Display its dimensions, shape and size. Practice indexing and slicing.


import numpy as np

arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print("Array:",arr)


print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Size:", arr.size)


print("First Matrix:",arr[0])


print("First Row:",arr[0, 0])


print("Last Element:",arr[-1, -1, -1])


print("Slicing:",arr[:, :, 0:2])

# Question 9 Create a 4x4 matrix and use reshape(), resize(), transpose and diagonal extraction. Solution:
import numpy as np

arr = np.arange(1, 17)

# Reshape
matrix = arr.reshape(4, 4)

print("Original Matrix:")
print(matrix)

# Transpose
print("Transpose:")
print(matrix.T)

# Diagonal
print("Diagonal:")
print(np.diag(matrix))

# Resize
arr.resize(2, 8)

print("After Resize:")
print(arr)

