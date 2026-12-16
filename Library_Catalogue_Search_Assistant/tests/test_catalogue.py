import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import (
    clean_catalogue,
    local_parse_fallback,
    REQUIRED_COLUMNS,
    get_filters
)


class CatalogueTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(
            Path(__file__).resolve().parents[1]
            / "data"
            / "library_catalogue.csv"
        )

    def test_required_columns(self):
        self.assertEqual(
            list(clean_catalogue(self.df).columns),
            REQUIRED_COLUMNS
        )

    def test_150_rows(self):
        self.assertEqual(len(clean_catalogue(self.df)), 150)

    def test_unique_ids(self):
        self.assertFalse(
            clean_catalogue(self.df).book_id.duplicated().any()
        )

    def test_missing_column_rejected(self):
        with self.assertRaises(ValueError):
            clean_catalogue(self.df.drop(columns=["shelf"]))

    def test_empty_dataset_rejected(self):
        with self.assertRaises(ValueError):
            clean_catalogue(self.df.iloc[0:0])

    def test_empty_text_rejected(self):
        d = self.df.copy()
        d.loc[0, "title"] = "   "
        with self.assertRaises(ValueError):
            clean_catalogue(d)

    def test_negative_copies_rejected(self):
        d = self.df.copy()
        d.loc[0, "copies_available"] = -1
        with self.assertRaises(ValueError):
            clean_catalogue(d)

    def test_decimal_copies_rejected(self):
        d = self.df.copy()
        d["copies_available"] = d["copies_available"].astype(float)
        d.loc[0, "copies_available"] = 2.5
        with self.assertRaises(ValueError):
            clean_catalogue(d)

    def test_bad_level_rejected(self):
        d = self.df.copy()
        d.loc[0, "level"] = "Expert"
        with self.assertRaises(ValueError):
            clean_catalogue(d)

    def test_fallback_subject(self):
        d = clean_catalogue(self.df)
        f = local_parse_fallback(
            "beginner book on DBMS available now", d
        )
        self.assertEqual(f["subject"], "DBMS")
        self.assertEqual(f["level"], "Beginner")
        self.assertIs(f["available_only"], True)

    def test_available_book_detection(self):
        d = clean_catalogue(self.df)
        f = local_parse_fallback(
            "Find available Python books", d
        )
        self.assertEqual(f["subject"], "Python")
        self.assertTrue(f["available_only"])

    def test_unavailable_book_detection(self):
        d = clean_catalogue(self.df)
        f = local_parse_fallback(
            "Find unavailable Python books", d
        )
        self.assertEqual(f["subject"], "Python")
        self.assertFalse(f["available_only"])

    def test_out_of_stock_detection(self):
        d = clean_catalogue(self.df)
        f = local_parse_fallback(
            "Find out of stock books", d
        )
        self.assertFalse(f["available_only"])

    def test_missing_api_key_fallback(self):
        d = clean_catalogue(self.df)
        filters, source = get_filters(
            "Find available Python books", d, ""
        )
        self.assertEqual(filters["subject"], "Python")
        self.assertTrue(filters["available_only"])
        self.assertIn("Local keyword fallback", source)

    @patch("app.Groq", side_effect=Exception("Authentication failed"))
    def test_invalid_api_key_fallback(self, mock_groq):
        d = clean_catalogue(self.df)
        filters, source = get_filters(
            "Find available Python books", d, "invalid_test_key"
        )
        self.assertEqual(filters["subject"], "Python")
        self.assertTrue(filters["available_only"])
        self.assertEqual(source, "Automatic local fallback")
        mock_groq.assert_called_once()


if __name__ == "__main__":
    unittest.main()
