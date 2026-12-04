import numpy as np



#Q1. Arithmetic Operations
#Create two NumPy arrays:

a = np.array([10, 20, 30, 40, 50])
b = np.array([2, 4, 5, 8, 10])

#Perform addition, subtraction, multiplication, division and power operations.
import numpy as np

print("Addition:", np.add(a, b))
print("Subtraction:", np.subtract(a, b))
print("Multiplication:", np.multiply(a, b))
print("Division:", np.divide(a, b))
print("Power:", np.power(a, b))


# Q2. Mathematical Functions
#Create an array containing numbers from 1 to 10. Apply:
#- Square root
#- Square
#- Exponential
#- Logarithm
#- Rounding operations

import numpy as np

arr = np.arange(1, 11)

print("Original:", arr)

print("Square Root:", np.sqrt(arr))
print("Square:", np.square(arr))
print("Exponential:", np.exp(arr))
print("Logarithm:", np.log(arr))

decimal = np.array([2.3, 3.7, 4.5, 5.8])

print("Round:", np.round(decimal))
print("Floor:", np.floor(decimal))
print("Ceil:", np.ceil(decimal))




# Q3. Statistical Calculations
#Create an array of 10 student marks. Calculate:
#- Mean
#- Median
#- Standard deviation
#- Variance
#- Minimum and maximum marks

import numpy as np

marks = np.array([
    45, 60, 75, 80, 90,
    55, 70, 85, 95, 65
])

print("Marks:", marks)

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Standard Deviation:", np.std(marks))
print("Variance:", np.var(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))




