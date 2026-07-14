"""
Port of com.soumya.helpers.Converter (Converter.java).

Builds a JSON string by hand (no json.dumps) to match the original's
exact formatting choices:
  - numeric-looking fields are emitted unquoted, with a trailing ".0"
    stripped (so "1" and "1.0" in the CSV both become 1, not 1.0)
  - everything else is quoted as a plain string
  - a field that is empty in the CSV row is *omitted entirely* from the
    JSON object for that row (this matches the original behavior,
    including its quirk: if the *last* field in a row is empty, the
    preceding field keeps a trailing comma, since the comma decision is
    based on array position, not on whether a key/value was written)
"""

from typing import List

from .csv_helper import get_header, get_header_length, parse_csv_string
from .exceptions import CSVFormatViolationException


def numeric_value_handler(s: str) -> str:
    """Return an unquoted numeric literal if `s` parses as a number,
    otherwise return `s` wrapped in double quotes."""
    try:
        d = float(s)
    except ValueError:
        return f'"{s}"'

    res = repr(d)

    if "." not in res:
        # Very large/small magnitudes repr() without a decimal point
        # (e.g. scientific notation); nothing sensible to trim.
        return res

    int_part, frac_part = res.split(".", 1)

    return int_part if int(frac_part) == 0 else f"{int_part}.{frac_part}"


def to_json_string(data: List[str], beautify: bool) -> str:
    """Convert CSV lines (header included, as `data[0]`) into a JSON
    array string. Raises CSVFormatViolationException if any row doesn't
    have the same number of fields as the header."""
    json_str = ""

    attr = get_header(data)
    attr_len = get_header_length(data)

    rows = data[1:]  # mirrors Java's data.remove(0)

    for i, row in enumerate(rows):
        arr = parse_csv_string(row)

        if len(arr) != attr_len:
            raise CSVFormatViolationException()

        if beautify:
            json_str += "\n\t"
        json_str += "{"

        for j, value in enumerate(arr):
            if len(value) != 0:
                if beautify:
                    json_str += "\n\t\t"
                json_str += f'"{attr[j]}":'
                if beautify:
                    json_str += " "
                json_str += numeric_value_handler(value)
                json_str += "" if j == len(arr) - 1 else ","

        if beautify:
            json_str += "\n\t"
        json_str += "}"
        json_str += "" if i == len(rows) - 1 else ","

    return "[\n" + json_str + "\n]"
