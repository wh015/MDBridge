from mdbridge.model.movie import MovieModel
from typing import Dict, Any, Iterator
from mdbridge.reader.base_reader import BaseReader
from mdbridge.writer.base_writer import BaseWriter


class BaseAdapter:
    def serialize(self, reader: BaseReader) -> Iterator[MovieModel]:
        raise NotImplementedError

    def deserialize(self, writer: BaseWriter, movies: Iterator[MovieModel]):
        raise NotImplementedError
