from dataclasses import dataclass
from typing import Optional

@dataclass
class MovieModel:
    title: str
    year: Optional[int] = None
    imdb_id: Optional[str] = None
    rating: Optional[float] = None
    watched_date: Optional[str] = None
