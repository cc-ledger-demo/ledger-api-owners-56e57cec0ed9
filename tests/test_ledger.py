import unittest

from src.handlers.ledger import load_settings, get_default_currency


class LedgerTest(unittest.TestCase):
    def test_settings_include_default_currency(self):
        self.assertIn("default_currency", load_settings())

    def test_get_default_currency(self):
        self.assertEqual(get_default_currency(), "EUR")
