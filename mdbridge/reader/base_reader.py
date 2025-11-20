from typing import Iterator, Dict, Any

class BaseReader:
    def read(self) -> Iterator[Dict[str, Any]]:
        """Returns dict stream from data source"""
        raise NotImplementedError
