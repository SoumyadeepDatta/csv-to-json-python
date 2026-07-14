import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import unittest

from csv_to_json.converter import numeric_value_handler, to_json_string
from csv_to_json.csv_helper import parse_csv_string
from csv_to_json.exceptions import CSVFormatViolationException


class TestCSVHelper(unittest.TestCase):
    def test_simple_split(self):
        self.assertEqual(parse_csv_string("a,b,c"), ["a", "b", "c"])

    def test_quoted_comma_is_preserved(self):
        self.assertEqual(
            parse_csv_string('a,"b,c",d'),
            ["a", '"b,c"', "d"],
        )

    def test_trailing_empty_field(self):
        self.assertEqual(parse_csv_string("a,b,"), ["a", "b", ""])


class TestNumericValueHandler(unittest.TestCase):
    def test_integer_string(self):
        self.assertEqual(numeric_value_handler("1"), "1")

    def test_decimal_string(self):
        self.assertEqual(numeric_value_handler("1.10"), "1.1")

    def test_non_numeric_string_is_quoted(self):
        self.assertEqual(numeric_value_handler("Washington"), '"Washington"')


class TestToJsonString(unittest.TestCase):
    def test_basic_conversion(self):
        data = [
            "county,state,fips,cases,deaths",
            "Snohomish,Washington,53061,1,0",
        ]
        result = to_json_string(data, beautify=False)
        self.assertIn('"county":"Snohomish"', result)
        self.assertIn('"cases":1', result)

    def test_empty_field_is_omitted(self):
        data = [
            "county,state,fips,cases,deaths",
            "New York City,New York,,1,0",
        ]
        result = to_json_string(data, beautify=False)
        self.assertNotIn('"fips"', result)

    def test_mismatched_column_count_raises(self):
        data = [
            "a,b,c",
            "1,2",  # missing a column
        ]
        with self.assertRaises(CSVFormatViolationException):
            to_json_string(data, beautify=False)


if __name__ == "__main__":
    unittest.main()
