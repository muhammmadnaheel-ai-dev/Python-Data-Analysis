# Question 7 STUDENT DATASET ANALYZER
#Create a structured NumPy array containing 10 students with:
#- Student name
#- Age
#- Marks
#- Attendance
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