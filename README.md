# csv-to-json (Python port)

A Python port of [SoumyadeepDatta/csv-to-json](https://github.com/SoumyadeepDatta/csv-to-json),
a small CLI tool that converts a CSV file into a JSON array.

This is a direct, behavior-preserving port of the original Java/Maven
project — same CLI prompts, same output format, same edge-case handling
(right down to numeric formatting and how empty fields are omitted).
It has been verified to produce **byte-for-byte identical output** to the
original Java program on the included `covid.csv` sample, in both plain
and beautified modes.

## Project layout

```
csv-to-json-python/
├── main.py                      # CLI entry point (port of App.java)
├── csv_to_json/
│   ├── csv_helper.py             # quote-aware CSV line parser (port of CSV.java)
│   ├── converter.py              # CSV -> JSON string builder (port of Converter.java)
│   └── exceptions.py             # CSVFormatViolationException
├── tests/
│   └── test_converter.py         # unit tests
└── covid.csv                     # sample data, same as the original repo
```

No third-party dependencies — everything uses the Python standard library.

## Usage

```bash
python3 main.py
```

You'll be prompted the same way as the original:

```
 -----------------------------------------------------------------------
|			CONVERTER [Version 1.0.0]			|
 -----------------------------------------------------------------------
 File path : covid.csv
 Press Y to beautify. Press any other key to ignore : Y
 Write successful !!! (3 ms)
 -----------------------------------------------------------------------
|		      THANK YOU FOR USING CONVERTER			|
 -----------------------------------------------------------------------
```

The result is written to `output.txt` in the current directory, just like
the original.

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

## Notes on the port

- **Numeric detection**: a field is written as an unquoted number if it
  parses as a float (matching the original's `Double.parseDouble` check).
  A trailing `.0` is stripped, so `1` and `1.0` in the CSV both become
  `1` in the JSON — same as the original.
- **Empty fields are dropped**: if a CSV cell is empty, that key is
  omitted from the JSON object entirely for that row (this is how the
  original behaves, e.g. rows in `covid.csv` with a blank `fips` column
  simply have no `"fips"` key in the output).
- **Quoted commas**: the CSV parser understands a comma inside a quoted
  field (e.g. `"Doe, John"`) and won't split on it, matching the
  original's custom parser (it does not strip the surrounding quotes,
  same as the original).
- **Malformed rows**: a row whose field count doesn't match the header
  raises `CSVFormatViolationException`, same as the original.
