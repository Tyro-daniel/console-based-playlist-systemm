from authentication import AuthenticationSystem
from playlist_manager import PlaylistManager
from song import Song


class PlaylistApp:
    """Console-based application to manage playlists and songs."""

    def __init__(self, use_demo_data: bool = False) -> None:
        """Create authentication and playlist services, optionally loading samples."""
        self.auth_system = AuthenticationSystem()
        self.playlist_manager = PlaylistManager()
        self._demo_data_loaded = False
        if use_demo_data:
            self.load_demo_data()

    def load_demo_data(self) -> None:
        """Populate the application with sample data for demonstration purposes."""
        if self._demo_data_loaded:
            return

        self.playlist_manager.create_playlist("Chill Mix")
        self.playlist_manager.add_song_to_playlist(
            "Chill Mix", Song("Sunset", "Nova Bloom", "Pop")
        )
        self.playlist_manager.add_song_to_playlist(
            "Chill Mix", Song("Midnight Drive", "Blue Echo", "Jazz")
        )

        self.playlist_manager.create_playlist("Workout")
        self.playlist_manager.add_song_to_playlist(
            "Workout", Song("Fire", "Apex", "Electronic")
        )
        self.playlist_manager.add_song_to_playlist(
            "Workout", Song("Run It", "Speed Lane", "Dance")
        )
        self._demo_data_loaded = True

    def login(self) -> bool:
        """Prompt for credentials until login succeeds or the account is locked."""
        print("\n=== Playlist Authentication ===")
        while True:
            if self.auth_system.is_locked():
                print("Your account is locked. Please wait 5 minutes before trying again.")
                return False
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            success, message = self.auth_system.attempt_login(username, password)
            print(message)
            if success:
                print("Access granted. Welcome to the playlist manager.")
                return True

    def display_menu(self) -> None:
        """Print the available playlist-management options."""
        print("\n=== Playlist Management System ===")
        print("1. Create a playlist")
        print("2. Add a song to a playlist")
        print("3. Change song details")
        print("4. Rename a playlist")
        print("5. Remove a playlist")
        print("6. Remove a song from a playlist")
        print("7. Display all playlists")
        print("8. Find duplicate songs")
        print("9. Sort playlists by name")
        print("10. Sort songs in all playlists by name")
        print("11. Shuffle songs in all playlists")
        print("12. Export playlists to a text file")
        print("13. Load playlists from a file")
        print("14. Quit")

    def _prompt_for_song(self) -> Song:
        """Collect song details and return a Song, rejecting empty fields."""
        name = input("Song name: ").strip()
        singer = input("Singer name: ").strip()
        genre = input("Genre: ").strip()
        if not name or not singer or not genre:
            raise ValueError("Song name, singer and genre cannot be empty.")
        return Song(name, singer, genre)

    def create_playlist_menu(self) -> None:
        """Ask for a playlist name and display the creation result."""
        name = input("Enter playlist name: ").strip()
        try:
            self.playlist_manager.create_playlist(name)
            print(f"Playlist '{name}' created successfully.")
        except ValueError as exc:
            print(f"Error: {exc}")

    def add_song_menu(self) -> None:
        """Ask for a playlist and song details, then add the song."""
        playlist_name = input("Playlist name: ").strip()
        try:
            song = self._prompt_for_song()
            self.playlist_manager.add_song_to_playlist(playlist_name, song)
            print(f"Song '{song.name}' added successfully to '{playlist_name}'.")
        except ValueError as exc:
            print(f"Error: {exc}")

    def change_song_menu(self) -> None:
        """Collect replacement details and report whether the song was updated."""
        playlist_name = input("Playlist name: ").strip()
        song_name = input("Current song name to change: ").strip()
        new_name = input("New song name: ").strip()
        new_singer = input("New singer name: ").strip()
        new_genre = input("New genre: ").strip()
        try:
            updated = self.playlist_manager.change_song_in_playlist(
                playlist_name, song_name, new_name, new_singer, new_genre
            )
            if updated:
                print(f"Song '{song_name}' updated in '{playlist_name}'.")
            else:
                print(f"Song '{song_name}' was not found in '{playlist_name}'.")
        except ValueError as exc:
            print(f"Error: {exc}")

    def rename_playlist_menu(self) -> None:
        """Ask for old and new playlist names and report the result."""
        old_name = input("Current playlist name: ").strip()
        new_name = input("New playlist name: ").strip()
        try:
            self.playlist_manager.rename_playlist(old_name, new_name)
            print(f"Playlist renamed from '{old_name}' to '{new_name}'.")
        except ValueError as exc:
            print(f"Error: {exc}")

    def remove_playlist_menu(self) -> None:
        """Ask which playlist to remove and report whether it existed."""
        name = input("Playlist name to remove: ").strip()
        if self.playlist_manager.remove_playlist(name):
            print(f"Playlist '{name}' removed successfully.")
        else:
            print(f"Playlist '{name}' was not found.")

    def remove_song_menu(self) -> None:
        """Ask which song to remove and report whether it was found."""
        playlist_name = input("Playlist name: ").strip()
        song_name = input("Song name to remove: ").strip()
        try:
            removed = self.playlist_manager.remove_song_from_playlist(
                playlist_name, song_name
            )
            if removed:
                print(f"Song '{song_name}' removed from '{playlist_name}'.")
            else:
                print(f"Song '{song_name}' not found in '{playlist_name}'.")
        except ValueError as exc:
            print(f"Error: {exc}")

    def display_playlists(self) -> None:
        """Print every playlist and its songs in alphabetical playlist order."""
        if not self.playlist_manager.playlists:
            print("No playlists have been created yet.")
            return
        for playlist_name in self.playlist_manager.list_playlists_sorted():
            playlist = self.playlist_manager.playlists[playlist_name]
            print(f"\nPlaylist: {playlist.name}")
            if not playlist.songs:
                print("  No songs in this playlist.")
                continue
            for index, song in enumerate(playlist.songs, start=1):
                print(f"  {index}. {song.format_for_display()}")

    def duplicate_song_menu(self) -> None:
        """Display duplicate songs and the playlists containing them."""
        duplicates = self.playlist_manager.find_duplicate_songs()
        if not duplicates:
            print("No duplicate songs were found.")
            return
        print("Duplicate songs found:")
        for key, playlist_names in duplicates.items():
            song_name, singer, genre = key
            print(
                f"- {song_name.title()} by {singer.title()} ({genre.title()}) "
                f"in: {', '.join(playlist_names)}"
            )

    def sort_playlists_menu(self) -> None:
        """Print playlist names in ascending alphabetical order."""
        sorted_names = self.playlist_manager.list_playlists_sorted()
        if not sorted_names:
            print("No playlists available to sort.")
            return
        print("Playlist order (ascending):")
        for index, name in enumerate(sorted_names, start=1):
            print(f"  {index}. {name}")

    def sort_songs_menu(self) -> None:
        """Sort every playlist's songs by name and display the updated lists."""
        if not self.playlist_manager.playlists:
            print("No playlists available to sort.")
            return
        self.playlist_manager.sort_songs_in_all_playlists()
        print("Songs in all playlists sorted by name.")
        self.display_playlists()

    def shuffle_songs_menu(self) -> None:
        """Shuffle every playlist's songs and display the updated lists."""
        if not self.playlist_manager.playlists:
            print("No playlists available to shuffle.")
            return
        self.playlist_manager.shuffle_songs_in_all_playlists()
        print("Songs in all playlists have been shuffled.")
        self.display_playlists()

    def export_playlists_menu(self) -> None:
        """Ask for an export path, save playlists, and report file errors."""
        file_name = input("Enter file path to export to: ").strip()
        file_name = file_name or "playlists_export.txt"
        try:
            path = self.playlist_manager.export_playlists(file_name)
            print(f"Playlists exported successfully to '{path}'.")
        except OSError as exc:
            print(f"Error writing export file: {exc}")

    def import_playlists_menu(self) -> None:
        """Ask for an export file path, import its playlists, and report errors."""
        file_name = input("Enter export file path to import: ").strip()
        try:
            self.playlist_manager.import_playlists_from_file(file_name)
            print(f"Playlists imported successfully from '{file_name}'.")
        except (FileNotFoundError, OSError, ValueError) as exc:
            print(f"Error importing playlists: {exc}")

    def run(self) -> None:
        """Authenticate the user, dispatch menu choices, and exit on option 14."""
        if not self.login():
            print("Application closed because the user did not log in successfully.")
            return

        while True:
            self.display_menu()
            option = input("Select an option: ").strip()
            if option == "1":
                self.create_playlist_menu()
            elif option == "2":
                self.add_song_menu()
            elif option == "3":
                self.change_song_menu()
            elif option == "4":
                self.rename_playlist_menu()
            elif option == "5":
                self.remove_playlist_menu()
            elif option == "6":
                self.remove_song_menu()
            elif option == "7":
                self.display_playlists()
            elif option == "8":
                self.duplicate_song_menu()
            elif option == "9":
                self.sort_playlists_menu()
            elif option == "10":
                self.sort_songs_menu()
            elif option == "11":
                self.shuffle_songs_menu()
            elif option == "12":
                self.export_playlists_menu()
            elif option == "13":
                self.import_playlists_menu()
            elif option == "14":
                print("Goodbye.")
                break
            else:
                print("Invalid option. Please choose a number from the menu.")
