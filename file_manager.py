"""
File manager module for the CET3016 Music Playlist Sorter.

Handles importing and exporting playlists using text files.
"""

from song import Song
from playlist import Playlist


class FileManager:
    """Manage playlist data stored in text files."""

    def export_playlists(self, playlists, filename="playlists.txt"):
        """Export playlists and their songs into a readable text file."""

        try:
            with open(filename, "w", encoding="utf-8") as file:
                for playlist in playlists:
                    file.write(f"Playlist: {playlist.name}\n")

                    if not playlist.songs:
                        file.write("No songs in this playlist.\n")
                    else:
                        for song in playlist.songs:
                            file.write(
                                f"Song: {song.name} | "
                                f"Singer: {song.singer} | "
                                f"Genre: {song.genre}\n"
                            )

                    file.write("\n")

            print(f"Playlists exported successfully to {filename}.")
            return True

        except OSError as error:
            print(f"Export failed: {error}")
            return False

    def import_playlist(self, filename):
        """Import playlists and songs from a text file."""

        playlists = []
        current_playlist = None

        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()

                    if not line or line == "No songs in this playlist.":
                        continue

                    if line.startswith("Playlist: "):
                        playlist_name = line[len("Playlist: "):]
                        current_playlist = Playlist(playlist_name)
                        playlists.append(current_playlist)

                    elif line.startswith("Song: ") and current_playlist:
                        details = line[len("Song: "):].split(" | ")

                        if len(details) != 3:
                            raise ValueError("Invalid song format.")

                        song_name = details[0].removeprefix("Song: ").strip()
                        singer = details[1].removeprefix("Singer: ")
                        genre = details[2].removeprefix("Genre: ")

                        current_playlist.add_song(
                            Song(song_name, singer, genre)
                        )

            print(f"Imported {len(playlists)} playlist(s) successfully.")
            return playlists

        except (OSError, ValueError) as error:
            print(f"Import failed: {error}")
            return []

