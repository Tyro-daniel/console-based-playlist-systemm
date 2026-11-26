"""Backward-compatible imports for the modular playlist system."""

from authentication import AuthenticationSystem
from playlist import Playlist
from playlist_app import PlaylistApp
from playlist_manager import PlaylistManager
from song import Song

__all__ = [
    "AuthenticationSystem",
    "Playlist",
    "PlaylistApp",
    "PlaylistManager",
    "Song",
]


if __name__ == "__main__":
    from main import main

    main()
