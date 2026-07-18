# 📊 Pandas File Handling Project

## Overview

This project demonstrates how to work with multiple file formats using the **Pandas** library in Python. It was completed as part of a Data Science assignment to practice importing, exploring, and performing basic analysis on datasets stored in different formats.

The project includes working with the following file types:

- CSV (.csv)
- Parquet (.parquet)
- Excel (.xlsx)
- JSON (.json)
- Pickle (.pkl)

---

## Objectives

The main objectives of this project are to:

- Import datasets from different file formats into Pandas DataFrames.
- Display the first and last six rows of each dataset.
- Select and display three columns from each DataFrame.
- Calculate the minimum and maximum values of a numerical column in the CSV dataset.
- Calculate the mean of a numerical column in the Excel dataset.
- Explore the datasets using Pandas functions such as `info()` and `describe()`.

---

## Technologies Used

- Python 3
- Pandas
- NumPy
- OpenPyXL
- PyArrow
- Git & GitHub

---

## Project Structure

```
Pandas-File-Handling/
│
├── data/
│   ├── Teen_Mental_Health_Dataset.csv
│   ├── sample1.parquet
│   ├── Titanic.xlsx
│   ├── Sarcasm_Headlines_Dataset.json
│   └── Teen_Mental_Health_Dataset.pkl
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Features

✔ Read CSV, Parquet, Excel, JSON and Pickle files.

✔ Store each dataset in a separate Pandas DataFrame.

✔ Display the first and last six rows of every dataset.

✔ Select and print three columns from each DataFrame.

✔ Calculate descriptive statistics such as:
- Minimum value
- Maximum value
- Mean

✔ Display DataFrame information using `info()` and summary statistics using `describe()`.

---

## Installation

Clone the repository

```bash
git clone https://github.com/saaniabdulbasitbangahim-tech/pandas-file-handling.git
```

Navigate into the project folder

```bash
cd pandas-file-handling
```

Install the required libraries


```

Run the program

```bash
python main.py
```

---

## What I Learned

Through this project, I gained practical experience in:

- Reading datasets from multiple file formats.
- Exploring data using Pandas.
- Selecting and filtering DataFrames.
- Performing basic statistical analysis.
- Creating and reading Pickle files.
- Organizing a Python project for GitHub.

---

## Future Improvements

Some improvements I plan to make include:

- Adding exception handling (`try...except`) for file loading.
- Visualizing datasets using Matplotlib and Seaborn.
- Refactoring repetitive code into reusable functions.

---

## Author

**Abdul Basit Bangahim Saani**

Computer Science Student

Interested in Data Science, Machine Learning, Artificial Intelligence  and Software Development.
And an Aspiring ML and AI Engineer 
---

## License

This project is shared for educational purposes and learning.
