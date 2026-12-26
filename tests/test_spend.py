import io
import unittest

from cloud_spend_lens import summarize


class SpendTests(unittest.TestCase):
    def test_monthly_totals_and_currencies(self):
        data = io.StringIO(
            "date,provider,service,currency,cost\n"
            "2026-01-01,A,Compute,USD,1.10\n"
            "2026-01-02,A,Compute,USD,2.20\n"
            "2026-01-03,A,Compute,EUR,4.00\n"
            "2026-02-01,B,Storage,USD,-0.50\n"
        )
        self.assertEqual(summarize(data), [
            {"month": "2026-01", "currency": "EUR", "service": "Compute", "cost": "4.00"},
            {"month": "2026-01", "currency": "USD", "service": "Compute", "cost": "3.30"},
            {"month": "2026-02", "currency": "USD", "service": "Storage", "cost": "-0.50"},
        ])

    def test_group_by_provider(self):
        data = io.StringIO(
            "date,provider,service,currency,cost\n"
            "2026-01-01,A,Compute,USD,1\n"
            "2026-01-02,A,Storage,USD,2\n"
        )
        self.assertEqual(summarize(data, "provider")[0]["cost"], "3")

    def test_missing_columns(self):
        with self.assertRaisesRegex(ValueError, "CSV must contain"):
            summarize(io.StringIO("date,cost\n"))

    def test_invalid_rows(self):
        for row in ("bad,A,B,USD,1", "2026-01-01,A,B,USD,NaN",
                    "2026-01-01,A,B,USD,abc", "2026-01-01,,B,USD,1"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "row 2"):
                summarize(io.StringIO("date,provider,service,currency,cost\n" + row + "\n"))


if __name__ == "__main__":
    unittest.main()
