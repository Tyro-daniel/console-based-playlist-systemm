import random
from typing import List

from named_entity import NamedEntity
from song import Song


class Playlist(NamedEntity):
    """Represents a playlist and the songs stored inside it."""

    def __init__(self, name: str, songs: List[Song] | None = None) -> None:
        """Create a named playlist with the supplied songs or an empty list."""
        self.set_name(name)
        self.songs = songs if songs is not None else []

    def add_song(self, song: Song) -> None:
        """Append a song to the end of this playlist."""
        self.songs.append(song)

    def remove_song_by_name(self, song_name: str) -> bool:
        """Remove the first case-insensitive name match and report success."""
        for index, song in enumerate(self.songs):
            if song.name.lower() == song_name.strip().lower():
                del self.songs[index]
                return True
        return False

    def update_song(
        self,
        song_name: str,
        new_name: str,
        new_singer: str,
        new_genre: str,
    ) -> bool:
        """Update the first matching song and return whether it was found."""
        for song in self.songs:
            if song.name.lower() == song_name.strip().lower():
                song.name = new_name.strip()
                song.singer = new_singer.strip()
                song.genre = new_genre.strip()
                return True
        return False

    def sort_songs_by_name(self) -> None:
        """Sort this playlist's songs alphabetically without regard to case."""
        self.songs.sort(key=lambda song: song.name.lower())

    def shuffle_songs(self) -> None:
        """Randomize the order of songs in this playlist."""
        random.shuffle(self.songs)

    def get_song_names(self) -> List[str]:
        """Return the names of this playlist's songs in their current order."""
        return [song.name for song in self.songs]

    def format_for_display(self) -> str:
        """Return a compact description of the playlist."""
        return f"{self.name} ({len(self.songs)} song(s))"
