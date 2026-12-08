from pathlib import Path
from typing import Dict, List, Optional, Tuple

from playlist import Playlist
from song import Song


class PlaylistManager:
    """High-level controller for playlist creation, modification, and export."""

    def __init__(self) -> None:
        """Initialize an empty mapping of playlist names to Playlist objects."""
        self._playlists: Dict[str, Playlist] = {}

    @property
    def playlists(self) -> Dict[str, Playlist]:
        """Expose playlists for existing console and test code."""
        return self._playlists

    def create_playlist(self, name: str) -> Playlist:
        """Validate, create, store, and return a uniquely named playlist.

        Raises:
            ValueError: If the name is blank or already in use.
        """
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Playlist name cannot be empty.")
        if cleaned_name.lower() in {key.lower() for key in self.playlists}:
            raise ValueError(f"Playlist '{cleaned_name}' already exists.")

        playlist = Playlist(cleaned_name)
        self.playlists[cleaned_name] = playlist
        return playlist

    def rename_playlist(self, old_name: str, new_name: str) -> None:
        """Rename an existing playlist while preventing blank or duplicate names.

        Raises:
            ValueError: If either name is invalid or the original is missing.
        """
        original_name = old_name.strip()
        replacement_name = new_name.strip()

        if not original_name or not replacement_name:
            raise ValueError("Playlist names cannot be empty.")
        if original_name not in self.playlists:
            raise ValueError(f"Playlist '{original_name}' does not exist.")
        if replacement_name.lower() in {
            key.lower()
            for key in self.playlists
            if key.lower() != original_name.lower()
        }:
            raise ValueError(f"Playlist '{replacement_name}' already exists.")

        playlist = self.playlists.pop(original_name)
        playlist.name = replacement_name
        self.playlists[replacement_name] = playlist

    def remove_playlist(self, name: str) -> bool:
        """Remove a playlist by exact name and report whether it existed."""
        cleaned_name = name.strip()
        if cleaned_name in self.playlists:
            del self.playlists[cleaned_name]
            return True
        return False

    def add_song_to_playlist(self, playlist_name: str, song: Song) -> None:
        """Find a playlist and append the supplied song to it."""
        self.get_playlist(playlist_name).add_song(song)

    def change_song_in_playlist(
        self,
        playlist_name: str,
        song_name: str,
        new_name: str,
        new_singer: str,
        new_genre: str,
    ) -> bool:
        """Update a named song in a playlist and return whether it was found.

        Raises:
            ValueError: If the requested playlist does not exist.
        """
        playlist = self.get_playlist(playlist_name)
        return playlist.update_song(song_name, new_name, new_singer, new_genre)

    def remove_song_from_playlist(self, playlist_name: str, song_name: str) -> bool:
        """Remove a song by name and report whether it was found.

        Raises:
            ValueError: If the requested playlist does not exist.
        """
        return self.get_playlist(playlist_name).remove_song_by_name(song_name)

    def get_playlist(self, name: str) -> Playlist:
        """Return a playlist by case-insensitive name.

        Raises:
            ValueError: If no playlist has the requested name.
        """
        cleaned_name = name.strip()
        for playlist_name, playlist in self.playlists.items():
            if playlist_name.lower() == cleaned_name.lower():
                return playlist
        raise ValueError(f"Playlist '{cleaned_name}' does not exist.")

    def list_playlists_sorted(self) -> List[str]:
        """Return playlist names in case-insensitive alphabetical order."""
        return sorted(self.playlists.keys(), key=str.lower)

    def sort_songs_in_all_playlists(self) -> None:
        """Sort the songs in every playlist by name in ascending order."""
        for playlist in self.playlists.values():
            playlist.sort_songs_by_name()

    def shuffle_songs_in_all_playlists(self) -> None:
        """Randomize the song order in every playlist."""
        for playlist in self.playlists.values():
            playlist.shuffle_songs()

    def find_duplicate_songs(self) -> Dict[Tuple[str, str, str], List[str]]:
        """Map each repeated song identity to the playlists where it appears."""
        occurrences: Dict[Tuple[str, str, str], List[str]] = {}
        for playlist_name, playlist in self.playlists.items():
            for song in playlist.songs:
                occurrences.setdefault(song.identity_key, []).append(playlist_name)

        duplicates: Dict[Tuple[str, str, str], List[str]] = {}
        for key, playlist_names in occurrences.items():
            if len(playlist_names) > 1:
                duplicates[key] = sorted(set(playlist_names), key=str.lower)
        return duplicates

    def export_playlists(self, file_path: str | Path) -> str:
        """Write playlists in the readable text format and return the file path.

        Parent directories are created when needed. Existing files are replaced.
        """
        export_path = Path(file_path)
        export_path.parent.mkdir(parents=True, exist_ok=True)

        lines: List[str] = []
        for playlist_name in self.list_playlists_sorted():
            playlist = self.playlists[playlist_name]
            lines.append(f"Playlist: {playlist.name}")
            if not playlist.songs:
                lines.append("  No songs in this playlist.")
            else:
                for song in playlist.songs:
                    lines.append(f"  - {song.name} | {song.singer} | {song.genre}")
            lines.append("")

        export_path.write_text("\n".join(lines), encoding="utf-8")
        return str(export_path)

    def import_playlists_from_file(self, file_path: str | Path) -> None:
        """Load playlists and valid song rows from a previously exported text file.

        Songs are added to matching playlists already held by this manager.

        Raises:
            FileNotFoundError: If the import file does not exist.
            OSError: If the file cannot be read.
            ValueError: If imported playlist data fails validation.
        """
        import_path = Path(file_path)
        if not import_path.exists():
            raise FileNotFoundError(f"File '{import_path}' does not exist.")

        current_playlist_name: Optional[str] = None
        for raw_line in import_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("Playlist:"):
                current_playlist_name = line.replace("Playlist:", "", 1).strip()
                if current_playlist_name and current_playlist_name not in self.playlists:
                    self.create_playlist(current_playlist_name)
                continue
            if line.startswith("-"):
                if current_playlist_name is None:
                    continue
                song_part = line[1:].strip()
                parts = [part.strip() for part in song_part.split("|")]
                if len(parts) != 3:
                    continue
                song_name, singer, genre = parts
                self.add_song_to_playlist(
                    current_playlist_name,
                    Song(song_name, singer, genre),
                )
