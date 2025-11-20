from typing import Any, Dict, Iterator
from mdbridge.model.movie import MovieModel
from mdbridge.adapter.base_adapter import BaseAdapter
from mdbridge.reader.base_reader import BaseReader
from mdbridge.writer.base_writer import BaseWriter

class KinoriumAdapter(BaseAdapter):
    def serialize(self, reader: BaseReader) -> Iterator[MovieModel]:
        for item in reader.read():
            title = str(item.get("Original Title") or "").strip()
            if not title:
                continue

            year=item.get("Year") or None
            if year:
                years=year.split("-")
                if len(years) == 2:
                    diff=int(years[1]) - int(years[0])
                    if(diff > 1):
                        print(item)
                        continue

            yield MovieModel(
                title=title,
                year=int(item["Year"].split("-")[0]) if item.get("Year") else None,
                rating=(float(item["My rating"]) / 2) if item.get("My rating") else None,
                watched_date=item.get("Date"),
            )

    def deserialize(self, writer, movies):
        def items():
            for movie in movies:
                yield {
                    "Title": movie.title,
                    "Year": movie.year or "",
                    "Rating": int(movie.rating * 2) if movie.rating else "",
                    "Date": movie.watched_date or "",
                }

        writer.write(items())
