from typing import Any, Dict, Iterator
from mdbridge.model.movie import MovieModel
from mdbridge.adapter.base_adapter import BaseAdapter
from mdbridge.reader.base_reader import BaseReader
from mdbridge.writer.base_writer import BaseWriter

class LetterboxdAdapter(BaseAdapter):
    def serialize(self, reader: BaseReader) -> Iterator[MovieModel]:
        for item in reader.read():
            title = str(item.get("Name") or "").strip()
            if not title:
                continue

            yield MovieModel(
                title=title,
                year=int(item["Year"]) if item.get("Year") else None,
                rating=float(item["Rating"]) if item.get("Rating") else None,
                watched_date=item.get("WatchedDate"),
            )

    def deserialize(self, writer: BaseWriter, movies: Iterator[MovieModel]):
        def items():
            for movie in movies:
                yield {
                    "Date": movie.watched_date.split(" ")[0] if movie.watched_date else "",
                    "Name": movie.title,
                    "Year": movie.year or "",
                    "Letterboxd URI": "",
                    "Rating": movie.rating or "",
                }

        writer.write(items())
