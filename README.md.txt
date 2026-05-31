# dfutils

A lightweight Python utility library for exploratory data analysis, preprocessing, and visualization of tabular datasets using pandas.

---

## Features

dfutils provides simple tools for working with pandas DataFrames during early-stage data exploration.

### 1. Correlation Analysis

**Function:** `find_correlation(a, b)` (array a, array b)

Computes correlations between 2 arrays. Useful for identifying relationships, redundancy, or highly related variables.

---

### 2. Row Filtering by Threshold

**Function:** `filter_by_threshold(df, threshold)`

Removes rows where **any value in the row is below a given threshold**. Useful for cleaning low-quality or incomplete data entries.

---

### 3. Normalization

**Function:** `normalize(df)`

Scales values in a DataFrame to make columns comparable. Common preprocessing step before visualization or statistical analysis.

---

### 4. Histogram Plotting

**Function:** `histogram(array, name)`

Plots the distribution of each column in a DataFrame using histograms.

---

### 5. Multi-column Line Plot

**Function:** `multiline_plot(df)`

Plots each column in a DataFrame as a separate line on the same graph to compare trends across features.

---

### 6. Scatter Plot

**Function:** `scatterplot(x, y, namex, namey)`

Creates a scatter plot between two selected columns to visualize relationships or clustering patterns.

---

### 7. Log

**Function:** `log(num)`

Simply takes the log base 10 of num+1 and returns it.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/dfutils.git
cd dfutils
```

---

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install the package

#### Development mode (recommended while building)

```bash
pip install -e .
```

This installs the package in **editable mode**, so changes to your code are immediately reflected without reinstalling.

---

## Usage

```python
import dfutils as du

import pandas as pd

df = pd.read_csv("data.csv")

df_clean = du.normalize(df)

corr = du.find_correlation(df_clean)

du.scatterplot(df_clean, "feature1", "feature2")
```

---

## Notes

* Built for pandas DataFrames
* Intended for quick exploratory analysis
* Lightweight and easy to extend

---

## Future Ideas

* Heatmap correlation visualization
* PCA / dimensionality reduction tools
* Better plotting customization options
* Support for grouped / categorical analysis

Currently this library is just functions taken from previous projects so the functions may seem inconsistent. Please don't hesitate to report issues or make pull requests :)
