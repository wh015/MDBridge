import csv
from typing import Iterator, Dict, Any

from mdbridge.reader.base_reader import BaseReader

class CSVReader(BaseReader):
    def __init__(self, file_path: str, delimiter: str = ",", encoding="utf-8"):
        self.file_path = file_path
        self.delimiter = delimiter
        self.encoding = encoding

    def read(self) -> Iterator[Dict[str, Any]]:
        with open(self.file_path, mode="r", encoding=self.encoding, newline="") as f:
            reader = csv.DictReader(f, delimiter=self.delimiter)
            for row in reader:
                yield row
