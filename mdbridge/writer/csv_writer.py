import csv
from typing import Iterator, Dict, Any
from mdbridge.writer.base_writer import BaseWriter

class CSVWriter(BaseWriter):
    def __init__(self, file_path: str, fieldnames: list[str], delimiter: str = ",", enconding="utf-8"):
        self.file_path = file_path
        self.fieldnames = fieldnames
        self.delimiter = delimiter
        self.encoding = enconding

    def write(self, items: Iterator[Dict[str, Any]]):
        with open(self.file_path, "w", encoding=self.encoding, newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.fieldnames, delimiter=self.delimiter)
            writer.writeheader()
            for row in items:
                writer.writerow(row)
