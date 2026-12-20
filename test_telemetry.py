import unittest
from telemetry import parse
class Tests(unittest.TestCase):
    def test_valid(self): self.assertEqual(parse('{"temperature_c":25,"humidity_pct":60}'),(25,60))
    def test_bad(self):
        with self.assertRaises(ValueError): parse('{"temperature_c":25,"humidity_pct":101}')
