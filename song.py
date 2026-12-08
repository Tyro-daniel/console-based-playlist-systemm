from typing import Tuple

from named_entity import NamedEntity


class Song(NamedEntity):
    """Represents a single song in a playlist."""

    def __init__(self, name: str, singer: str, genre: str) -> None:
        """Create a song with a validated name, singer, and genre."""
        self.set_name(name)
        self.singer = singer.strip()
        self.genre = genre.strip()

    @property
    def identity_key(self) -> Tuple[str, str, str]:
        """Return a case-insensitive identity key for duplicate detection."""
        return (self.name.lower(), self.singer.lower(), self.genre.lower())

    def format_for_display(self) -> str:
        """Return a compact string used in the console and export file."""
        return f"{self.name} - {self.singer} ({self.genre})"
