"""
Port of com.soumya.helpers.CSV (CSV.java).

A small hand-rolled CSV line parser: it understands quoted fields that
contain commas (it toggles on every `"` it sees, and only treats a comma
as a delimiter while it's "outside" an even number of quotes seen so far).
It does not otherwise strip the surrounding quote characters -- that
matches the original Java behavior exactly.
"""

from typing import List


def parse_csv_string(s: str) -> List[str]:
    """Split a single CSV line into fields, respecting quoted commas."""
    value = ""
    delim = 0
    fields: List[str] = []

    for ch in s:
        if ch == ",":
            if delim % 2 != 0:
                value += ch
            else:
                fields.append(value)
                value = ""
        else:
            if ch == '"':
                delim += 1
            value += ch

    fields.append(value)
    return fields


def get_header_length(data: List[str]) -> int:
    return len(data[0].split(","))


def get_header(data: List[str]) -> List[str]:
    return data[0].split(",")
