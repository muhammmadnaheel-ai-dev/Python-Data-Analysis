# QUERSTIO # 4  MATRIX OPERATIONS
#Create two 3x3 matrices.

#Tasks:
#- Perform matrix multiplication.
#- Calculate transpose.
#- Calculate determinant.
#- Calculate inverse.
#- Find matrix rank and trace.

import numpy as np

A = np.array([
    [1, 2, 3],
    [0, 1, 4],
    [5, 6, 0]
])

B = np.array([
    [2, 0, 1],
    [1, 3, 2],
    [4, 1, 0]
])

# Matrix multiplication
print("Multiplication:")
print(A @ B)

# Transpose
print("Transpose:")
print(A.T)

# Determinant
print("Determinant:", np.linalg.det(A))

# Inverse
print("Inverse:")
print(np.linalg.inv(A))

# Rank
print("Rank:", np.linalg.matrix_rank(A))

# Trace
print("Trace:", np.trace(A))





# Question 5 ADVANCED INDEXING AND ITERATION
#Create a 4x4 NumPy matrix containing values from 1 to 16.

#Tasks:
#- Select specific elements using fancy indexing.
#- Find even numbers using Boolean indexing.
#- Print elements using np.nditer().
#- Print indexes and values using np.ndenumerate().
#- Extract selected rows and columns using np.ix_().



arr = np.arange(1, 17).reshape(4, 4)

print("Matrix:")
print(arr)

#Fancy Indexing
print("Fancy Indexing:")
print(arr[[0, 2], [1, 3]])

#Boolean Indexing
print("Boolean Indexing:")
print(arr[arr % 2 == 0])

#np.nditer()
print("np.nditer():")
for value in np.nditer(arr):
    print(value)


#np.ndenumerate()
print("np.ndenumerate():")
for index, value in np.ndenumerate(arr):
    print(index, value)

#
print("np.ix_():")
rows = [0, 2]
cols = [1, 3]

print(arr[np.ix_(rows, cols)])


# Question # 6 VECTORIZATION AND MEMORY
#Create an array containing values from 1 to 1000.

#Tasks:
#- Multiply each element by 5 and add 10.
#- Compare vectorized operation performance with a normal loop.
#- Check nbytes, strides and flags.
#- Create C-order and Fortran-order arrays.

import numpy as np
import timeit

arr = np.arange(1, 1001)

# Vectorized operation
result = arr * 5 + 10

print(result)

# Normal loop
def normal_loop():
    output = []

    for x in arr:
        output.append(x * 5 + 10)

    return output

# Vectorized function
def vectorized():
    return arr * 5 + 10

print("Loop time:",
      timeit.timeit(normal_loop, number=100))

print("NumPy time:",
      timeit.timeit(vectorized, number=100))

# Memory properties
print("Nbytes:", arr.nbytes)
print("Strides:", arr.strides)
print("Flags:", arr.flags)

# C-order
c_arr = np.array(arr.reshape(20, 50), order="C")

# Fortran-order
f_arr = np.array(arr.reshape(20, 50), order="F")

print("C contiguous:", c_arr.flags.c_contiguous)
print("Fortran contiguous:", f_arr.flags.f_contiguous)