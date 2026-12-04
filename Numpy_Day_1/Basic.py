import numpy as np


# Question 1 Create a NumPy array containing numbers from 1 to 10. Display its dimensions, shape, size and data type.


arr = np.array([1,2,3,4,5,6,7,8,9,10])

print("Array",arr)
print("Array Shape",arr.shape)
print("Array Shape",arr.size)
print("Array Data Type",arr.dtype)
print("Arrsy Dimension",arr.ndim)


# Question 2 Create a 3x3 matrix using numbers from 1 to 9. Extract the first row, last column and diagonal elements.

matrix = np.arange(1,10).shape(3,3)
print("Qriginal", matrix)
print("First Row:",matrix[0, :])
print("Last Row :",matrix[-1, :])
print("Diagonal:",np.diag(matrix))


# Question 3 Create arrays using zeros(), ones(), arange() and linspace().


import numpy as np

zeros_arr = np.zeros(5)

ones_arr = np.ones(5)

range_arr = np.arange(1, 11, 2)

linear_arr = np.linspace(1, 10, 5)

print("Zeros:", zeros_arr)
print("Ones:", ones_arr)
print("Arange:", range_arr)
print("Linspace:", linear_arr)














