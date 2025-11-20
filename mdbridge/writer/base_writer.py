from typing import Iterator, Dict, Any

class BaseWriter:
    def write(self, items: Iterator[Dict[str, Any]]):
        """Write dict stream into the necessary format"""
        raise NotImplementedError
