# Day 2 – NumPy Mathematical Operations, Statistics & Broadcasting

## Overview
Day 2 focuses on mathematical operations, statistical functions, aggregation, broadcasting, logical operations, conditional operations, sorting, and searching using NumPy.

## Learning Objectives
By completing this day, I learned how to:
- Perform arithmetic and mathematical operations using NumPy.
- Apply statistical functions to NumPy arrays.
- Perform aggregation using `axis=0` and `axis=1`.
- Understand and apply NumPy broadcasting.
- Use comparison and logical operations.
- Filter and modify array values using conditional operations.
- Sort, search, and find unique values in arrays.

## Topics Covered

### 1. Arithmetic Operations
- `np.add()`
- `np.subtract()`
- `np.multiply()`
- `np.divide()`
- `np.power()`
- `np.mod()`
- `np.floor_divide()`
- `np.remainder()`

### 2. Mathematical Functions
- `np.sqrt()`
- `np.square()`
- `np.abs()`
- `np.exp()`
- `np.log()`
- `np.log10()`
- `np.sin()`, `np.cos()`, `np.tan()`
- `np.round()`, `np.floor()`, `np.ceil()`

### 3. Statistical Functions
- `np.mean()`
- `np.median()`
- `np.std()`
- `np.var()`
- `np.percentile()`
- `np.min()`, `np.max()`
- `np.sum()`, `np.prod()`
- `np.argmin()`, `np.argmax()`

### 4. Aggregation and Axis Operations
- `axis=0` – Column-wise operations
- `axis=1` – Row-wise operations
- Sum, mean, minimum, and maximum along an axis.

### 5. Broadcasting
- Understanding NumPy broadcasting.
- Scalar broadcasting.
- 1D and 2D array broadcasting.
- Broadcasting compatibility rules.

### 6. Comparison and Logical Operations
- Comparison operators: `>`, `<`, `==`, `!=`
- `np.greater()`
- `np.less()`
- `np.equal()`
- `np.logical_and()`
- `np.logical_or()`
- `np.logical_not()`
- `np.any()` and `np.all()`

### 7. Conditional Operations
- Boolean indexing
- `np.where()`
- `np.select()`
- `np.clip()`

### 8. Sorting and Searching
- `np.sort()`
- `np.argsort()`
- `np.argmax()`
- `np.argmin()`
- `np.searchsorted()`
- `np.unique()`

## Practice Questions

### Basic Level
1. Perform addition, subtraction, multiplication, and division on two NumPy arrays.
2. Calculate the square root, square, and absolute values of an array.
3. Find the mean, median, minimum, maximum, and sum of an array.

### Intermediate Level
4. Calculate row-wise and column-wise sums of a 2D array.
5. Use broadcasting to add a 1D array to a 2D array.
6. Filter values greater than 50 using Boolean indexing and `np.where()`.

### Advanced Level
7. Use logical operations to find values within a specific range.
8. Sort an array and find the indices of sorted elements using `np.argsort()`.
9. Find unique values and use `np.searchsorted()` on a sorted array.

## Repository Structure

```text
NumPy/
│
Numpy_Day_2/
│
├── Advance.py
├── Basic.py
├── Intermediate.py
└── README.md
```
```

## Key Learnings
- Performing mathematical calculations efficiently with NumPy.
- Understanding statistical analysis using arrays.
- Working with rows and columns using axis operations.
- Applying broadcasting rules.
- Filtering and comparing array values.
- Sorting and searching NumPy arrays.

## Status

**Day 2 – Completed**

Focus: Understanding concepts, practicing NumPy functions, and writing code independently.

---

**Next:** Day 3 – Continue the NumPy Learning Journey.