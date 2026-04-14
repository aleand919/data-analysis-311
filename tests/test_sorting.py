"""Tests for sorting.py"""

import unittest
import sys
import pandas as pd
sys.path.append('.')
from src.sorting import CaseSorter


SAMPLE_CSV = "tests/example_CSVs/311_Cases_SF_Sample.csv"
MISSING_CASEID = "tests/example_CSVs/311_Cases_missing_CaseID.csv"
NON_NUMERIC_CSV = "tests/example_CSVs/311_Cases_non_numeric.csv"
EMPTY_CSV = "tests/example_CSVs/311_Cases_empty_dataset.csv"


class TestCaseSorter(unittest.TestCase):
    """Tests for the CaseSorter class."""

    def test_init_raises_keyerror_when_required_column_missing(self) -> None:
        """Constructor should raise KeyError if required columns are missing."""
        df = pd.read_csv(MISSING_CASEID)
        with self.assertRaises(KeyError):
            CaseSorter(df)

    def test_sort_by_days_open_sorts_descending(self) -> None:
        """sort_by_days_open should sort days_open descending when ascending=False."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        sorted_df = sorter.sort_by_days_open(ascending=False, days_open_column="days_open")
        days_list = sorted_df["days_open"].tolist()

        self.assertEqual(days_list, sorted(days_list, reverse=True))

    def test_sort_by_days_open_sorts_ascending(self) -> None:
        """sort_by_days_open should sort days_open ascending when ascending=True."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        sorted_df = sorter.sort_by_days_open(ascending=True, days_open_column="days_open")
        days_list = sorted_df["days_open"].tolist()

        self.assertEqual(days_list, sorted(days_list))

    def test_sort_by_days_open_raises_keyerror_if_column_missing(self) -> None:
        """sort_by_days_open should raise KeyError if days_open_column not in df."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        with self.assertRaises(KeyError):
            sorter.sort_by_days_open(days_open_column="not_a_real_column")

    def test_create_urgency_ranking_has_at_least_10_categories(self) -> None:
        """Must rank at least 10 categories."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        ranking = sorter.create_urgency_ranking()
        self.assertGreaterEqual(len(ranking), 10)

    def test_sort_by_urgency_raises_valueerror_if_ranking_empty(self) -> None:
        """sort_by_urgency should raise ValueError if urgency_ranking is empty."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        with self.assertRaises(ValueError):
            sorter.sort_by_urgency({}, category_column="Category")

    def test_sort_by_urgency_raises_valueerror_if_no_ranked_categories_found(self) -> None:
        """
        If none of the ranking categories exist in the dataset,
        filtered_df becomes empty and your code raises ValueError.
        """
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        fake_ranking = {"THIS_CATEGORY_DOES_NOT_EXIST": 999}
        with self.assertRaises(ValueError):
            sorter.sort_by_urgency(fake_ranking, category_column="Category")

    def test_sort_by_urgency_filters_to_ranked_categories(self) -> None:
        """Returned df should include only categories present in urgency_ranking."""
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        ranking = sorter.create_urgency_ranking()
        sorted_df = sorter.sort_by_urgency(ranking, category_column="Category")

        for cat in sorted_df["Category"].tolist():
            self.assertIn(cat, ranking)

    def test_sort_by_urgency_sorts_by_urgency_then_days_open(self) -> None:
        """
        sort_by_urgency should sort by urgency descending, breaking ties by days_open descending.
        Does NOT require an 'urgency' column to be present in the returned DataFrame.
        """
        df = pd.read_csv(SAMPLE_CSV)
        sorter = CaseSorter(df)

        ranking = sorter.create_urgency_ranking()
        sorted_df = sorter.sort_by_urgency(ranking, category_column="Category")

        categories = sorted_df["Category"].tolist()
        days_list = sorted_df["days_open"].tolist()

        # Convert categories to urgency using the ranking dict
        urgencies = [ranking[cat] for cat in categories]

        for i in range(len(sorted_df) - 1):
            u1, u2 = urgencies[i], urgencies[i + 1]
            d1, d2 = days_list[i], days_list[i + 1]

            self.assertGreaterEqual(u1, u2)
            if u1 == u2:
                self.assertGreaterEqual(d1, d2)

    def test_sort_by_urgency_on_empty_dataset_raises_valueerror(self) -> None:
        """
        For an empty dataset, filtering results in empty df => ValueError (per your code).
        """
        df = pd.read_csv(EMPTY_CSV)
        sorter = CaseSorter(df)

        ranking = sorter.create_urgency_ranking()
        with self.assertRaises(ValueError):
            sorter.sort_by_urgency(ranking, category_column="Category")

    def test_sort_by_days_open_with_non_numeric(self) -> None:
        """
        Behavior depends on how the sample CSV is constructed.
        If days_open has non-numeric strings, pandas sorting may still work
        (lexicographic) OR raise during comparisons.

        This test accepts either outcome, but ensures the method runs
        without crashing the entire test suite.
        """
        df = pd.read_csv(NON_NUMERIC_CSV)
        sorter = CaseSorter(df)

        sorted_df = sorter.sort_by_days_open(
        ascending=False,
        days_open_column="days_open")

        self.assertIsInstance(sorted_df, pd.DataFrame)
        self.assertEqual(len(sorted_df), len(df))


if __name__ == "__main__":
    unittest.main()
    



