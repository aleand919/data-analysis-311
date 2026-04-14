"""Tests for analysis.py"""

import unittest
import sys
import pandas as pd
sys.path.append('.')
from src.analysis import Analyzer


SAMPLE_CSV = "tests/example_CSVs/311_Cases_SF_Sample.csv"
MISSING_CASEID = "tests/example_CSVs/311_Cases_missing_CaseID.csv"
EMPTY_CSV = "tests/example_CSVs/311_Cases_empty_dataset.csv"

REQUIRED_COLUMNS = [
        'CaseID', 'Status', 'Category', 'Street', 'Supervisor District',
        'Neighborhood', 'Police District', 'Latitude', 'Longitude', 'Point',
        'point_geom', 'OpenedDate', 'ClosedDate', 'days_open', 'selected'
    ]




class TestAnalyzer(unittest.TestCase):
    """Tests for the Analyzer class."""

    def test_init_missing_required_columns(self) -> None:
        df = pd.read_csv(MISSING_CASEID)
        with self.assertRaises(KeyError):
            Analyzer(df)

    def test_cases_above_average_per_neighborhood(self) -> None:
        df = pd.read_csv(SAMPLE_CSV)
        analyzer = Analyzer(df)

        result = analyzer.cases_above_average_per_neighborhood()

        # compute expected (only neighborhoods with >0 above-average cases)
        total = 0.0
        count = 0
        for v in df["days_open"]:
            total += float(v)
            count += 1
        avg = total / count

        expected: dict[str, int] = {}
        for i in range(len(df)):
            nbh = df["Neighborhood"][i]
            days = df["days_open"][i]
            if days > avg:
                expected[nbh] = expected.get(nbh, 0) + 1

        # Check: all expected neighborhoods have correct counts in result
        for nbh, exp_count in expected.items():
            self.assertEqual(result.get(nbh, 0), exp_count)

        # Check: result doesn't contain any negative counts
        for count_value in result.values():
            self.assertGreaterEqual(count_value, 0)

    def test_percentage_above_average_per_neighborhood(self) -> None:
        df = pd.read_csv(SAMPLE_CSV)
        analyzer = Analyzer(df)

        pct = analyzer.percentage_above_average_per_neighborhood()

        totals = analyzer.cases_per_neighborhood()
        above = analyzer.cases_above_average_per_neighborhood()

        for nbh, total_count in totals.items():
            above_count = above.get(nbh, 0)
            expected = (above_count / total_count) * 100
            self.assertAlmostEqual(pct[nbh], expected, places=6)

    def test_percentage_uses_column_arguments(self) -> None:
        df = pd.read_csv(SAMPLE_CSV).copy()

        df["NBH"] = df["Neighborhood"]
        df["OPEN_DAYS"] = df["days_open"]
        df = df.drop(columns=["Neighborhood", "days_open"])

        required = []
        for col in REQUIRED_COLUMNS:
            if col == "Neighborhood":
                required.append("NBH")
            elif col == "days_open":
                required.append("OPEN_DAYS")
            else:
                required.append(col)

        analyzer = Analyzer(df, required_columns=required)

        pct = analyzer.percentage_above_average_per_neighborhood(
            neighborhood_column="NBH",
            days_open_column="OPEN_DAYS",
        )

        self.assertTrue(len(pct) > 0)

    def test_empty_dataset_returns_empty_dicts(self) -> None:
        df = pd.read_csv(EMPTY_CSV)
        analyzer = Analyzer(df)

        self.assertEqual(analyzer.cases_per_neighborhood(), {})
        self.assertEqual(
            analyzer.cases_above_average_per_neighborhood(), {}
        )
        self.assertEqual(
            analyzer.percentage_above_average_per_neighborhood(), {}
        )