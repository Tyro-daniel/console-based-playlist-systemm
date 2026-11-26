import random
from typing import List

from named_entity import NamedEntity
from song import Song


class Playlist(NamedEntity):
    """Represents a playlist and the songs stored inside it."""

    def __init__(self, name: str, songs: List[Song] | None = None) -> None:
        self.set_name(name)
        self.songs = songs if songs is not None else []

    def add_song(self, song: Song) -> None:
        self.songs.append(song)

    def remove_song_by_name(self, song_name: str) -> bool:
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
        for song in self.songs:
            if song.name.lower() == song_name.strip().lower():
                song.name = new_name.strip()
                song.singer = new_singer.strip()
                song.genre = new_genre.strip()
                return True
        return False

    def sort_songs_by_name(self) -> None:
        self.songs.sort(key=lambda song: song.name.lower())

    def shuffle_songs(self) -> None:
        random.shuffle(self.songs)

    def get_song_names(self) -> List[str]:
        return [song.name for song in self.songs]

    def format_for_display(self) -> str:
        """Return a compact description of the playlist."""
        return f"{self.name} ({len(self.songs)} song(s))"
