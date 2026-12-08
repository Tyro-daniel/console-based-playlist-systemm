# Console-Based Playlist Manager

This project is a Python console application for managing music playlists.

## Login credentials
- Username: user123
- Password: Givemetheykey123

## How to run
From the project folder:

```bash
python main.py
```

Optional demo data:

```bash
python main.py --demo
```

## Features included
- User authentication with 3 failed attempts and 5-minute lockout
- Create playlists
- Add songs
- Update song details
- Rename playlists
- Remove playlists
- Remove songs
- Display all playlists and songs
- Detect duplicate songs across playlists
- Sort playlists by name
- Sort songs in all playlists by name
- Shuffle songs in all playlists
- Export playlists to a text file
- Import playlists from a previously exported file
- Automated test suite with 9 tests

## Test command
```bash
python -m unittest discover -s tests -q
```

## Code structure
- `main.py` - application entry point
- `playlist_app.py` - console menus and user interaction
- `authentication.py` - login and account lockout logic
- `playlist_manager.py` - playlist and song operations
- `playlist.py` - playlist data and list operations
- `song.py` - song data
- `playlist_system.py` - backward-compatible imports for the original module name

