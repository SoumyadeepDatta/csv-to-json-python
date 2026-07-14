"""
Port of com.soumya.App (App.java).

Same CLI flow as the original:
  1. Prompt for a CSV file path.
  2. Prompt Y/N for pretty-printing ("beautify").
  3. Convert and write the result to output.txt in the current directory.
"""

import sys
import time
from typing import List

from csv_to_json.converter import to_json_string
from csv_to_json.exceptions import CSVFormatViolationException


def read_file(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n").rstrip("\r") for line in f]


def write_to_file(data: str) -> None:
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(data)


def main() -> None:
    print(" -----------------------------------------------------------------------")
    print("|\t\t\tCONVERTER [Version 1.0.0]\t\t\t|")
    print(" -----------------------------------------------------------------------")

    path = input(" File path : ")

    start_time = time.time()

    try:
        data = read_file(path)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        return

    yn = input(" Press Y to beautify. Press any other key to ignore : ")
    beautify = yn.strip().upper() == "Y"

    if len(data) > 1:
        try:
            write_to_file(to_json_string(data, beautify))
            elapsed_ms = int((time.time() - start_time) * 1000)
            print(f" Write successful !!! ({elapsed_ms} ms)")
        except CSVFormatViolationException as e:
            print(e, file=sys.stderr)
            elapsed_ms = int((time.time() - start_time) * 1000)
            print(f" Write unsuccessful !!! ({elapsed_ms} ms)", file=sys.stderr)
        finally:
            print(" -----------------------------------------------------------------------")
            print("|\t\t      THANK YOU FOR USING CONVERTER\t\t\t|")
            print(" -----------------------------------------------------------------------")


if __name__ == "__main__":
    main()
