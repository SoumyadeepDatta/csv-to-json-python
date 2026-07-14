"""Port of com.soumya.helpers.CSVFormatViolationException."""


class CSVFormatViolationException(Exception):
    def __str__(self) -> str:
        return "CSV format violated"
