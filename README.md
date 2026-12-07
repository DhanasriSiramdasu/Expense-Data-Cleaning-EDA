
# Expense Data Cleaning & Exploratory Analysis

## 1. Project Overview

This project performs data preprocessing and exploratory
data analysis on a fictional personal expense dataset.

It uses Python, NumPy, Pandas and Matplotlib to clean
expense records, handle missing values, identify duplicate
transactions and visualize category-wise expenses.

## 2. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Unittest

## 3. Dataset Description

The dataset contains fictional expense transactions.

Features:
- Transaction_ID
- Date
- Category
- Description
- Amount
- Payment_Mode

The original dataset contains 16 records, including
missing values and a duplicate transaction.

## 4. Data Cleaning

The following operations were performed:

- Loaded the CSV dataset using Pandas.
- Identified missing values.
- Converted expense amounts into numeric format.
- Replaced missing amounts using the median.
- Identified and removed duplicate transaction IDs.
- Flagged negative expenses as invalid.
- Converted dates into datetime format.
- Reset the DataFrame index.

## 5. Exploratory Data Analysis

Calculated:

- Total expenses
- Average expenses
- Maximum expense
- Minimum expense
- Category-wise expense totals
- Transaction count by category

## 6. Visualization

Created a labelled bar chart to compare total expenses
across different categories.

Chart location:
outputs/category_expenses.png

## 7. Testing

Used Python unittest to test:

- Normal cleaning
- Missing values
- Duplicate transactions
- Legitimate repeated amounts
- Negative expenses
- Empty datasets

## 8. How to Run

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

Run tests:

python -m unittest discover -s tests -v

## 9. Observations

- Shopping has the highest total expense.
- Entertainment has the lowest total expense.
- Missing expense values were handled using median imputation.
- Confirmed duplicate transactions were removed.
- Legitimate purchases with identical amounts were preserved.

## 10. Limitations

- The dataset is fictional and relatively small.
- Median imputation may not represent the actual
  missing transaction amount.
- Duplicate identification relies on transaction IDs.
- The analysis is descriptive and does not predict
  future expenses.
