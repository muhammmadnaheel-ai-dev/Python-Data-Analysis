# NumPy Day 3 – Advanced NumPy

## Overview

This folder contains my Day 3 learning and coding practice of **Advanced NumPy**.

In this day, I learned advanced NumPy concepts, including array manipulation, matrix operations, random number generation, advanced indexing, missing value handling, file operations, and performance optimization.

The main goal was to improve my understanding of NumPy and learn how to perform advanced numerical and data operations efficiently.

## Repository Structure

```text
Numpy_Day_3/
│
├── Advance.py
├── Basic.py
├── Intermediate.py
└── README.md
```

## Topics Covered

### 1. Array Joining
- `np.concatenate()`
- `np.vstack()`
- `np.hstack()`
- `np.stack()`
- `np.column_stack()`
- `np.row_stack()`

### 2. Array Splitting
- `np.split()`
- `np.array_split()`
- `np.vsplit()`
- `np.hsplit()`

### 3. Array Insertion and Deletion
- `np.insert()`
- `np.append()`
- `np.delete()`
- `np.resize()`

### 4. Matrix Operations
- Matrix creation
- Matrix multiplication
- `np.dot()`
- `np.matmul()`
- `@` operator
- Transpose
- Inverse
- Determinant
- Matrix rank
- Trace
- Identity matrix

### 5. Random Number Generation
- `np.random.rand()`
- `np.random.randn()`
- `np.random.randint()`
- `np.random.random()`
- `np.random.choice()`
- `np.random.seed()`
- `np.random.default_rng()`

### 6. Set Operations
- `np.unique()`
- `np.union1d()`
- `np.intersect1d()`
- `np.setdiff1d()`
- `np.setxor1d()`
- `np.isin()`

### 7. Advanced Indexing
- Integer indexing
- Boolean indexing
- Fancy indexing
- Multidimensional indexing
- `np.ix_()`
- `np.take()`
- `np.take_along_axis()`

### 8. Array Iteration
- Normal loops
- `np.nditer()`
- `np.ndenumerate()`
- `np.ndindex()`

### 9. Missing and Infinite Values
- `np.nan`
- `np.inf`
- `np.isnan()`
- `np.isinf()`
- `np.isfinite()`
- `np.nanmean()`
- `np.nanmedian()`
- `np.nansum()`
- `np.nan_to_num()`

### 10. NumPy File Operations
- `np.save()`
- `np.load()`
- `np.savez()`
- `np.savez_compressed()`
- `np.savetxt()`
- `np.loadtxt()`
- `np.genfromtxt()`

### 11. Vectorization and Performance
- Vectorization
- Broadcasting
- `np.vectorize()`
- `np.where()`
- `np.frompyfunc()`
- Performance comparison

### 12. Memory Layout
- C-order and F-order
- `np.ascontiguousarray()`
- `np.asfortranarray()`
- Array flags
- Strides
- Itemsize
- Nbytes

### 13. Structured and Record Arrays
- Structured arrays
- Custom `dtype`
- Fields
- Record arrays

### 14. Masked Arrays
- `np.ma.array()`
- `np.ma.masked_invalid()`
- `np.ma.masked_equal()`
- `np.ma.masked_where()`
- `np.ma.mean()`

### 15. Polynomial Operations
- `np.poly1d()`
- `np.polyadd()`
- `np.polysub()`
- `np.polymul()`
- `np.polydiv()`
- `np.polyval()`
- `np.polyfit()`
- `np.roots()`

### 16. Fast Fourier Transform (FFT)
- `np.fft.fft()`
- `np.fft.ifft()`
- `np.fft.fftfreq()`
- `np.fft.fftshift()`

### 17. Memory-Mapped Arrays
- `np.memmap()`
- Read mode
- Write mode
- Read and write mode

## Practice Questions

The following advanced practice questions were completed to improve practical understanding:

1. Array Joining and Splitting
2. Matrix Operations
3. Random Number Generation
4. Set Operations
5. Advanced Indexing
6. Missing Values and File Handling
7. Student Dataset Analyzer

## Mini Project – Student Dataset Analyzer

Created a Student Dataset Analyzer using NumPy.

**Features:**
- Created a structured array of 10 students.
- Stored student names, ages, marks, and attendance.
- Filtered students with marks greater than 80.
- Calculated average marks.
- Identified and handled missing values.
- Used masked arrays to exclude invalid marks.

## Learning Outcomes

After completing Day 3, I can:

- Perform advanced NumPy array operations.
- Join, split, insert, and delete array elements.
- Perform matrix and mathematical operations.
- Generate random numerical data.
- Apply advanced indexing and filtering.
- Handle missing and infinite values.
- Read and save NumPy data files.
- Understand broadcasting and vectorization.
- Work with structured and masked arrays.
- Build a basic data analysis project using NumPy.

## Technologies Used

- Python
- NumPy
- VS Code
- Git and GitHub

## Learning Progress

**Day 3: Completed – Advanced NumPy**

This practice is part of my Python Data Analysis learning journey, building a strong foundation for Pandas, Data Analysis, and Machine Learning.

---

**Author:** Muhammad Naheel  
**Field:** BS Artificial Intelligence  
**University:** COMSATS University Islamabad, Wah Campus