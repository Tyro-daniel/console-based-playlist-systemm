import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from playlist_system import AuthenticationSystem, PlaylistManager, Song


class AuthenticationSystemTests(unittest.TestCase):
    """Verify valid login and failed-attempt lockout behaviour."""

    def test_valid_login_succeeds(self):
        """Accept the configured credentials."""
        auth = AuthenticationSystem()
        result, message = auth.attempt_login("user123", "Givemetheykey123")
        self.assertTrue(result)
        self.assertIn("Login successful", message)

    def test_invalid_login_reduces_attempts_and_locks_after_three_failures(self):
        """Reject wrong credentials and lock the account after three failures."""
        auth = AuthenticationSystem()

        for _ in range(2):
            result, _ = auth.attempt_login("wrong", "wrong")
            self.assertFalse(result)

        result, message = auth.attempt_login("wrong", "wrong")
        self.assertFalse(result)
        self.assertIn("locked", message.lower())
        self.assertTrue(auth.is_locked())


class PlaylistManagerTests(unittest.TestCase):
    """Exercise playlist and song operations through PlaylistManager."""

    def setUp(self):
        """Create a playlist containing two songs for each test."""
        self.manager = PlaylistManager()
        self.manager.create_playlist("Chill")
        self.manager.add_song_to_playlist("Chill", Song("Sunset", "Nova Bloom", "Pop"))
        self.manager.add_song_to_playlist("Chill", Song("Midnight Drive", "Blue Echo", "Jazz"))

    def test_add_song_to_playlist(self):
        """Add a song to an existing playlist."""
        self.manager.add_song_to_playlist("Chill", Song("Dreams", "Nova Bloom", "Indie"))
        self.assertEqual(len(self.manager.playlists["Chill"].songs), 3)

    def test_sort_songs_sorts_every_playlist(self):
        """Sort songs by name in every playlist managed by the application."""
        self.manager.create_playlist("Road Trip")
        self.manager.add_song_to_playlist(
            "Road Trip", Song("Zulu", "Singer", "Pop")
        )
        self.manager.add_song_to_playlist(
            "Road Trip", Song("Alpha", "Singer", "Pop")
        )

        self.manager.sort_songs_in_all_playlists()

        self.assertEqual(
            self.manager.get_playlist("Chill").get_song_names(),
            ["Midnight Drive", "Sunset"],
        )
        self.assertEqual(
            self.manager.get_playlist("Road Trip").get_song_names(),
            ["Alpha", "Zulu"],
        )

    def test_shuffle_songs_shuffles_every_playlist(self):
        """Apply the shuffle operation to every playlist."""
        self.manager.create_playlist("Road Trip")
        self.manager.add_song_to_playlist(
            "Road Trip", Song("First", "Singer", "Pop")
        )
        self.manager.add_song_to_playlist(
            "Road Trip", Song("Second", "Singer", "Pop")
        )

        with patch(
            "playlist.random.shuffle",
            side_effect=lambda songs: songs.reverse(),
        ) as shuffle:
            self.manager.shuffle_songs_in_all_playlists()

        self.assertEqual(shuffle.call_count, 2)
        self.assertEqual(
            self.manager.get_playlist("Chill").get_song_names(),
            ["Midnight Drive", "Sunset"],
        )
        self.assertEqual(
            self.manager.get_playlist("Road Trip").get_song_names(),
            ["Second", "First"],
        )

    def test_change_song_details_updates_existing_song(self):
        """Replace details on a song found by its current name."""
        result = self.manager.change_song_in_playlist("Chill", "Sunset", "Golden Hour", "Nova Bloom", "Synth")
        self.assertTrue(result)
        updated_song = self.manager.get_playlist("Chill").songs[0]
        self.assertEqual(updated_song.name, "Golden Hour")
        self.assertEqual(updated_song.genre, "Synth")

    def test_remove_playlist_removes_related_songs(self):
        """Remove a playlist from the manager."""
        self.manager.create_playlist("Workout")
        self.manager.add_song_to_playlist("Workout", Song("Run", "Luca", "Electronic"))
        self.manager.remove_playlist("Workout")
        self.assertNotIn("Workout", self.manager.playlists)

    def test_find_duplicate_songs_reports_playlists_with_repeated_song(self):
        """Report each playlist containing a repeated song identity."""
        self.manager.create_playlist("Road Trip")
        self.manager.add_song_to_playlist("Road Trip", Song("Sunset", "Nova Bloom", "Pop"))
        duplicates = self.manager.find_duplicate_songs()
        self.assertIn(("sunset", "nova bloom", "pop"), duplicates)
        self.assertIn("Chill", duplicates[("sunset", "nova bloom", "pop")])
        self.assertIn("Road Trip", duplicates[("sunset", "nova bloom", "pop")])

    def test_export_playlists_creates_export_file(self):
        """Write playlist and song details to a text file."""
        temp_dir = tempfile.TemporaryDirectory()
        export_path = Path(temp_dir.name) / "playlist_export.txt"
        self.manager.export_playlists(export_path)

        self.assertTrue(export_path.exists())
        content = export_path.read_text(encoding="utf-8")
        self.assertIn("Playlist: Chill", content)
        self.assertIn("Sunset", content)
        temp_dir.cleanup()


if __name__ == "__main__":
    unittest.main()
