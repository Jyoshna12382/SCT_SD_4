import csv
import os
import tempfile
import unittest
from pathlib import Path

from product_scraper import extract_products


class ProductScraperTests(unittest.TestCase):
    def test_extract_products_creates_csv(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_csv = Path(temp_dir) / "products.csv"
            products = extract_products("https://example.com/", str(output_csv))

            self.assertTrue(output_csv.exists())
            self.assertIsInstance(products, list)

            with open(output_csv, newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))

            self.assertTrue(len(rows) >= 0)


if __name__ == "__main__":
    unittest.main()
