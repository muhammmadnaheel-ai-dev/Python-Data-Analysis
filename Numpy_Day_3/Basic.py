# Q1. ARRAY JOINING AND SPLITTING
#Create two NumPy arrays:
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

#Tasks:
#- Combine them using concatenate().
#- Use hstack() and vstack().
#- Split the combined array into 3 equal parts.


# Concatenate
combined = np.concatenate((a, b))
print("Concatenate:", combined)

# Horizontal
print("Horizontal:", np.hstack((a, b)))

# Vertical
print("Vertical:")
print(np.vstack((a, b)))

# Split
parts = np.split(combined, 3)

print("Split:")
for part in parts:
    print(part)




# Question 2 RANDOM NUMBERS AND SET OPERATIONS
#Create two arrays:
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])

#Tasks:
#- Find common elements.
#- Find unique elements.
#- Find union and difference.
#- Generate 10 random integers between 1 and 100.

# Common elements
print("Common:", np.intersect1d(a, b))

# Unique elements
print("Unique:", np.unique(np.concatenate((a, b))))

# Union
print("Union:", np.union1d(a, b))

# Difference
print("Difference:", np.setdiff1d(a, b))

# Random numbers
rng = np.random.default_rng(42)

random_numbers = rng.integers(1, 101, size=10)

print("Random:", random_numbers)




# Question 3 MISSING VALUES AND FILE HANDLING
#Create:
arr = np.array([10, 20, np.nan, 40, 50])

#Tasks:
#- Identify the missing value.
#- Calculate nanmean().
#- Replace the missing value using nan_to_num().
#- Save the array to a .npy file and load it.


# Identify missing values
print("Missing:", np.isnan(arr))

# Calculate mean
print("Mean:", np.nanmean(arr))

# Replace missing value
clean = np.nan_to_num(arr, nan=0)

print("Clean:", clean)

# Save
np.save("student_marks.npy", clean)

# Load
loaded = np.load("student_marks.npy")

print("Loaded:", loaded)







