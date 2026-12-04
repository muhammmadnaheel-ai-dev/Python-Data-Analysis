#Q7. STUDENT DATASET ANALYZER
#Create a structured NumPy array containing 10 students with:
#- Student name
#- Age
#- Marks
#- Attendance

#Tasks:
#- Create the structured array.
#- Find students with marks greater than 80.
#- Calculate average marks.
#- Handle missing values.
#- Use a masked array to exclude invalid marks.

import numpy as np


# 1. CREATE STRUCTURED NUMPY ARRAY
students = np.array([
    ("Ali", 20, 85, 90),
    ("Ahmed", 21, 78, 85),
    ("Sara", 19, 92, 95),
    ("Ayesha", 20, 88, 92),
    ("Usman", 22, 65, 80),
    ("Hassan", 21, np.nan, 75),
    ("Fatima", 20, 95, 98),
    ("Bilal", 19, 72, 70),
    ("Zain", 22, 81, 88),
    ("Noor", 20, np.nan, 90)
], dtype=[
    ("name", "U20"),
    ("age", "i4"),
    ("marks", "f8"),
    ("attendance", "f8")
])

print("========== STUDENT DATASET ==========")
print(students)


# 2. FIND STUDENTS WITH MARKS GREATER THAN 80

print("\n========== STUDENTS WITH MARKS > 80 ==========")

high_scorers = students[students["marks"] > 80]

for student in high_scorers:
    print(
        f"Name: {student['name']}, "
        f"Marks: {student['marks']}"
    )


# 3. CALCULATE AVERAGE MARKS
# np.nanmean() automatically ignores NaN values.

print("\n========== AVERAGE MARKS ==========")

average_marks = np.nanmean(students["marks"])

print("Average Marks:", average_marks)


# 4. HANDLE MISSING VALUES

print("\n========== MISSING VALUES ==========")

marks = students["marks"]

# Identify missing values
missing_values = np.isnan(marks)

print("Missing Values:", missing_values)
print("Total Missing Values:", np.sum(missing_values))

# Replace missing values with 0
clean_marks = np.nan_to_num(marks, nan=0)

print("Marks After Replacing NaN:", clean_marks)

# Create a copy of dataset and update marks
clean_students = students.copy()
clean_students["marks"] = clean_marks

print("\nDataset After Cleaning:")
print(clean_students)


# 5. USE MASKED ARRAY TO EXCLUDE INVALID MARKS

print("\n========== MASKED ARRAY ==========")

# Mask invalid values such as NaN
masked_marks = np.ma.masked_invalid(students["marks"])

print("Masked Marks:", masked_marks)

# Calculate average while excluding masked values
masked_average = np.ma.mean(masked_marks)

print("Average Without Invalid Marks:", masked_average)

# Find students with valid marks greater than 80
valid_high_scorers = (
    (students["marks"] > 80) &
    (~np.ma.getmaskarray(masked_marks))
)

print("\nValid Students With Marks > 80:")

for student in students[valid_high_scorers]:
    print(
        f"Name: {student['name']}, "
        f"Marks: {student['marks']}"
    )


print("\n========== FINAL SUMMARY ==========")

print("Total Students:", len(students))
print("Students With Marks > 80:", len(high_scorers))
print("Average Marks:", round(average_marks, 2))
print("Missing Marks:", np.sum(missing_values))
print("Masked Average:", round(float(masked_average), 2))

print("\nStudent Dataset Analysis Completed!")





#Q8. POLYNOMIAL AND FFT OPERATIONS

#Tasks:
#- Create two polynomials using np.poly1d().
#- Perform addition, subtraction and multiplication.
#- Find polynomial roots.
#- Use np.polyfit() to fit a polynomial to sample data.
#- Create a sample signal and perform FFT and inverse FFT.

import numpy as np

# Create polynomials
p1 = np.poly1d([1, 2, 1])
p2 = np.poly1d([1, 1])

# Addition
print("Addition:")
print(np.polyadd(p1, p2))

# Subtraction
print("Subtraction:")
print(np.polysub(p1, p2))

# Multiplication
print("Multiplication:")
print(np.polymul(p1, p2))

# Roots
print("Roots:")
print(np.roots([1, -5, 6]))

# Polynomial fitting
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

fit = np.polyfit(x, y, 1)

print("Fit:", fit)

# FFT
signal = np.array([0, 1, 0, -1])

frequency = np.fft.fft(signal)

print("FFT:", frequency)

# Inverse FFT
original = np.fft.ifft(frequency)

print("Original:", original)




#Q9. LARGE DATASET AND ADVANCED NUMPY

#Tasks:
#- Generate a large dataset using a NumPy random generator.
#- Store the dataset using np.memmap().
#- Generate random values.
#- Calculate mean, maximum and minimum.
#- Save data using np.savez_compressed().
#- Load saved data using np.load().
import numpy as np

# Random generator
rng = np.random.default_rng(42)

# Generate large dataset
data = rng.normal(50, 10, size=100000)

# Save using memmap
mapped = np.memmap(
    "large_dataset.dat",
    dtype="float64",
    mode="w+",
    shape=(100000,)
)

mapped[:] = data

mapped.flush()

# Read data
loaded = np.memmap(
    "large_dataset.dat",
    dtype="float64",
    mode="r",
    shape=(100000,)
)

print("Mean:", np.mean(loaded))
print("Maximum:", np.max(loaded))
print("Minimum:", np.min(loaded))

# Compressed saving
np.savez_compressed(
    "dataset.npz",
    data=loaded
)

# Load
saved = np.load("dataset.npz")

print("Loaded:", saved["data"][:10])