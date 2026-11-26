import sys

from playlist_app import PlaylistApp


def main() -> None:
    """Entry point for the application."""
    use_demo_data = "--demo" in sys.argv
    app = PlaylistApp(use_demo_data=use_demo_data)
    app.run()


if __name__ == "__main__":
    main()
