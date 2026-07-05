<div align="center">

# 📊 Data Analyst – Python Learning Repository

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge" />
</p>

> **A structured, hands-on learning repository for mastering Data Analysis with Python — from core Python fundamentals to advanced data manipulation using NumPy and Pandas.**

</div>

---

## 📁 Project Structure

```
Data Analyst/
│
├── 📂 python/
│   ├── 🐍 python.py                     # Core Python fundamentals & concepts
│   ├── 🐍 demo.py                       # Quick demo scripts
│   │
│   ├── 📂 PANDAS/
│   │   └── 🐍 pandas_exercise.py        # Comprehensive Pandas exercises & examples
│   │
│   └── 📂 NUMPY/
│       ├── 🐍 numpy_basics.py           # NumPy fundamentals & operations
│       └── 📂 ImageProcessingProject/   # Image processing with NumPy
│
├── 📊 hotel_booking.csv                 # Hotel bookings dataset (119,390 rows)
├── 📊 Book2.xlsx                        # Hotel data Excel workbook
├── 📊 campany.xlsx                      # Company dataset
└── 📊 employee.xlsx                     # Employee dataset
```

---

## 🚀 Topics Covered

### 🐍 Python Fundamentals (`python/python.py`)

| Topic | Description |
|-------|-------------|
| **Variables & Input** | Variables as containers, `input()` for user interaction |
| **Type Conversion** | Implicit (automatic) vs Explicit (manual) type conversion |
| **Operators** | Arithmetic, Comparison, Assignment, Logical, Bitwise, Membership, Identity |
| **Control Flow** | Conditionals and loops |
| **Data Structures** | Lists, tuples, sets, dictionaries |
| **Functions** | Defining and calling functions |
| **OOP** | Classes, objects, and inheritance |

---

### 🔢 NumPy Basics (`python/NUMPY/numpy_basics.py`)

NumPy (Numerical Python) is the backbone of scientific computing in Python.

#### Array Creation
```python
import numpy as np

# 1D Array
a = np.array([1, 2, 3, 4, 5])

# 2D Array
arr = np.array([[30, 40, 40], [40, 30.8, 10]])
print(arr.shape)   # → (2, 3)  — rows × columns
print(arr.dtype)   # → float64
print(arr.astype(int))  # Type conversion
```

#### Mathematical Operations
```python
arr1 = np.array([30, 40, 60, 20, 10])
arr2 = np.array([30, 20, 10, 20, 20])

np.add(arr1, arr2)       # → [60, 60, 70, 40, 30]
np.subtract(arr1, arr2)  # → [0, 20, 50, 0, -10]
np.multiply(arr1, arr2)  # → [900, 800, 600, 400, 200]
np.divide(arr1, arr2)    # → [1., 2., 6., 1., 0.5]
np.sqrt(arr1)            # Square root of each element
np.exp(20)               # e^20 ≈ 485165195.41
```

#### Array Manipulation
```python
# Combining arrays
np.concatenate([arr1, arr2])     # Flatten and join
np.hstack([arr1, arr2])          # Horizontal stack (axis=1)
np.vstack([arr1, arr2])          # Vertical stack   (axis=0)
np.array_split(a, 3)             # Split into 3 parts

# Modifying arrays
np.append(a, 80)       # Add 80 to end → [... 80]
np.insert(a, 1, 70)   # Insert 70 at index 1
np.delete(a, 1)        # Remove element at index 1
```

#### Search, Sort & Filter
```python
np.sort(r)                   # Sort ascending
np.where(y % 2 == 0)         # Indices where condition is True
np.searchsorted(m, 2)        # Binary search in sorted array

# Boolean masking
filter_mask = arr > 35
arr[filter_mask]             # → only elements > 35

# Filter even numbers
even_mask = arr % 2 == 0
arr[even_mask]               # → [2, 4, 6]
```

#### 📈 Statistical & Aggregation Functions
```python
baked_food = [200, 300, 150, 130, 200, 280, 170, 188]
a = np.array(baked_food)

np.sum(a)       # → 1618    Total
np.min(a)       # → 130     Minimum
np.max(a)       # → 300     Maximum
np.mean(a)      # → 202.25  Average
np.median(a)    # → 194.0   Middle value (sorted)
np.std(a)       # → 55.68   Standard deviation
np.var(a)       # → 3100.44 Variance
np.cumsum(a)    # Cumulative sum → [200, 500, 650, ...]
np.cumprod(a)   # Cumulative product

import statistics as stats
stats.mode(baked_food)  # → 200 (most frequent)
```

#### 📊 Correlation Analysis
```python
tobacco = [30, 50, 10, 30, 50, 40]
deaths  = [100, 120, 70, 100, 120, 112]

np.corrcoef([tobacco, deaths])
# [[1.        , 0.99015454],
#  [0.99015454, 1.        ]]
# → Almost perfect POSITIVE correlation!

price = [300, 100, 350, 150, 200]
sales = [10,  20,   7,  17,   3]
np.corrcoef([price, sales])
# → -0.666  (inverse: ↑ price → ↓ sales)
```

> **Interpretation Guide:**
> | Value | Meaning |
> |-------|---------|
> | `+1.0` | Perfect positive (proportional) relationship |
> | `-1.0` | Perfect negative (inverse) relationship |
> | `0.0`  | No relationship |

---

### 🐼 Pandas (`python/PANDAS/pandas_exercise.py`)

> **Pandas** = *Panel Data + Python Data Analysis*  
> Created by **Wes McKinney** in **2008**  
> Handles both **relational** and **labelled** data efficiently.

#### Core Data Structures

**DataFrame** — a 2D labelled table:
```python
import pandas as pd

df = pd.DataFrame({
    'age':   [30, 25, 35],
    'name':  ['Alice', 'Bob', 'Charlie'],
    'score': [85.5, 92.0, 78.5]
})
#    age     name  score
# 0   30    Alice   85.5
# 1   25      Bob   92.0
# 2   35  Charlie   78.5
```

**Series** — a 1D labelled array (a single column):
```python
pd.Series([30, 35, 40],
          index=['2015 Sales', '2016 Sales', '2017 Sales'],
          name='Product A')
# 2015 Sales    30
# 2016 Sales    35
# 2017 Sales    40
# Name: Product A, dtype: int64
```

#### Reading Data Files
```python
# From CSV
data = pd.read_csv("hotel_booking.csv")

# From Excel  (install first: pip install openpyxl)
data = pd.read_excel("Book2.xlsx")

# Limit display rows
pd.set_option('display.max_rows', 5)
```

#### Exploring the Data
```python
data.head()       # First 5 rows
data.info()       # Schema: dtypes, non-null counts, memory
data.shape        # (119390, 14) — rows × columns
data.describe()   # Count, mean, std, min, max per column
```

**Example `info()` output:**
```
RangeIndex: 119390 entries, 0 to 119389
Data columns (total 14 columns):
  hotel                    119390 non-null  object
  is_canceled              119390 non-null  int64
  children                 119386 non-null  float64   ← has 4 nulls!
  country                  118902 non-null  object    ← has 488 nulls!
  ...
memory usage: 12.8+ MB
```

#### Handling Missing Data
```python
data.isnull().sum()            # Count nulls per column
# children    4
# country   488

data.dropna()                  # Remove rows with ANY null
data.fillna("Unknown")         # Fill all nulls with a value
data.fillna(method="ffill")    # Forward fill (previous value)
data.fillna(method="bfill")    # Backward fill (next value)

import numpy as np
data["children"] = data["children"].replace(np.nan, 0)
```

#### Removing Duplicates
```python
data.duplicated().sum()           # Count total duplicates → 56576
data.drop_duplicates("hotel")     # Keep first unique by 'hotel' column
```

#### Indexing & Selecting Data
```python
# Attribute / key access
wine_reviews.country            # Column as Series
wine_reviews['country']         # Same, bracket notation
wine_reviews['country'][0]      # Single value → 'Italy'

# iloc — integer position-based selection
wine_reviews.iloc[0]            # First row  (all columns)
wine_reviews.iloc[:, 0]         # First column (all rows)
wine_reviews.iloc[:3, 0]        # First 3 rows, first column
wine_reviews.iloc[[0,1,2], 0]   # Rows 0,1,2 — first column
```

#### Aggregations
```python
data["is_canceled"].mean()   # → 0.37 (37% cancellation rate)
data["is_canceled"].sum()    # → 44224 total cancellations
```

#### Saving Data
```python
df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
```

---

## 📦 Datasets Used

| File | Size | Rows | Description |
|------|------|------|-------------|
| `hotel_booking.csv` | ~25 MB | 119,390 | Full hotel booking records (36 columns incl. phone, credit card) |
| `Book2.xlsx` | ~8.5 MB | 119,390 | Cleaned hotel records (14 columns) |
| `campany.xlsx` | ~9 KB | — | Company data |
| `employee.xlsx` | ~9 KB | — | Employee data |

### Hotel Booking Columns (Book2.xlsx)
```
hotel | is_canceled | arrival_date_year | arrival_date_month
adults | children | babies | country | reserved_room_type
assigned_room_type | reservation_status | reservation_status_date
room_status | guest_type
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.x
- pip

### Install Dependencies
```bash
pip install pandas numpy openpyxl
```

| Package | Purpose |
|---------|--------|
| `pandas` | Data manipulation and analysis |
| `numpy` | Numerical computing & array operations |
| `openpyxl` | Reading/writing `.xlsx` Excel files |
| `statistics` | Built-in Python stats (no install needed) |

---

## 🏃 Running the Scripts

```bash
# Python fundamentals
python python/python.py

# NumPy exercises
python python/NUMPY/numpy_basics.py

# Pandas exercises
python python/PANDAS/pandas_exercise.py
```

> ⚠️ **Note:** The Pandas exercise file uses absolute paths for datasets (e.g. `C:\Users\HP\...`).  
> Update these paths to match your local machine before running.

---

## 🧠 Key Concepts Comparison

| Feature | NumPy | Pandas |
|---------|-------|--------|
| Core Structure | `ndarray` (N-dimensional) | `DataFrame` & `Series` |
| Primary Use | Numerical computation | Tabular / labelled data |
| Missing Data | Not natively handled | `isnull()`, `fillna()`, `dropna()` |
| Indexing | Integer-based only | Label (`loc`) + integer (`iloc`) |
| File I/O | Limited | CSV, Excel, JSON, SQL, Parquet |
| Statistics | `np.mean()`, `np.std()` | `df.describe()`, `df.groupby()` |

---

## 🗺️ Learning Path

```
📅 Week 1  ──▶  Python Basics
               Variables, Operators, Control Flow, Functions

📅 Week 2  ──▶  Python Advanced
               OOP, Modules, File Handling, Error Handling

📅 Week 3  ──▶  NumPy
               Arrays, Math Ops, Aggregation, Statistics

📅 Week 4  ──▶  Pandas
               DataFrames, Data Cleaning, Indexing, Groupby

📅 Week 5  ──▶  Real Projects
               EDA on Hotel Bookings, Visualization with Matplotlib
```

---

## 📊 Data Analysis Pipeline

```
 ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
 │  Raw     │───▶│  Load    │───▶│ Explore  │───▶│  Clean   │───▶│ Analyze  │
 │  Data    │    │          │    │          │    │          │    │          │
 └──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
                 read_csv()      head()           dropna()        mean()
                 read_excel()    info()           fillna()        groupby()
                                 shape            drop_dup()      corrcoef()
                                 describe()       replace()       visualize()
```

---

## 👩‍💻 Author

<div align="center">

**Anushka**  
*Aspiring Data Analyst*

_"Data is the new oil — and Python is the refinery."_

</div>

---

<div align="center">

⭐ **Star this repo if it helped you learn!** ⭐

Made with ❤️ and a lot of `pd.read_csv()` calls

</div>
