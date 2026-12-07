
import sys
import unittest
import pandas as pd
from pathlib import Path

# Allow importing main.py from the project root
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from main import clean_data


class TestExpenseCleaning(unittest.TestCase):

    def setUp(self):

        self.df = pd.DataFrame({
            "Transaction_ID": [
                "T001", "T002", "T003", "T003"
            ],
            "Date": [
                "2026-11-01",
                "2026-11-02",
                "2026-11-03",
                "2026-11-03"
            ],
            "Category": [
                "Food", "Travel", "Shopping", "Shopping"
            ],
            "Description": [
                "Lunch", "Bus", "Shoes", "Shoes"
            ],
            "Amount": [250, None, 400, 400],
            "Payment_Mode": [
                "UPI", "Cash", "Card", "Card"
            ]
        })

    # Test 1: Normal cleaning
    def test_normal_cleaning(self):

        result = clean_data(self.df)

        self.assertEqual(len(result), 3)

    # Test 2: Missing amount
    def test_missing_amount(self):

        result = clean_data(self.df)

        self.assertFalse(
            result["Amount"].isnull().any()
        )

    # Test 3: Duplicate transaction
    def test_duplicate_removal(self):

        result = clean_data(self.df)

        self.assertEqual(
            result["Transaction_ID"].nunique(),
            len(result)
        )

    # Test 4: Same amount, different IDs
    def test_legitimate_same_amount(self):

        data = self.df.copy()

        data.loc[1, "Amount"] = 250

        result = clean_data(data)

        self.assertEqual(
            (result["Amount"] == 250).sum(),
            2
        )

    # Test 5: Negative amount
    def test_negative_amount(self):

        data = self.df.copy()

        data.loc[0, "Amount"] = -100

        result = clean_data(data)

        self.assertTrue(
            (result["Amount"] >= 0).all()
        )

    # Test 6: Empty dataset
    def test_empty_dataset(self):

        empty_df = self.df.iloc[0:0].copy()

        result = clean_data(empty_df)

        self.assertEqual(len(result), 0)


if __name__ == "__main__":
    unittest.main()
