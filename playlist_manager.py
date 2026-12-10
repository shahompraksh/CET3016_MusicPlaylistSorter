
"""
Playlist manager module for the CET3016 Music Playlist Sorter.

This module manages multiple playlists and their operations.
"""

from playlist import Playlist


class PlaylistManager:
    """Manage the collection of playlists in the application."""

    def __init__(self):
        """Initialise an empty collection of playlists."""
        self.playlists = []

    def create_playlist(self, name):
        """Create and store a new playlist."""
        if not isinstance(name, str):
            return False

        name = name.strip()
        if not name or self.get_playlist(name) is not None:
            return False

        self.playlists.append(Playlist(name))
        return True

    def get_playlist(self, name):
        """Find a playlist by name, ignoring letter case."""
        if not isinstance(name, str) or not name.strip():
            return None

        name = name.strip()
        for playlist in self.playlists:
            if playlist.name.casefold() == name.casefold():
                return playlist

        return None

    def rename_playlist(self, old_name, new_name):
        """Rename an existing playlist."""
        playlist = self.get_playlist(old_name)

        if not isinstance(new_name, str):
            return False

        new_name = new_name.strip()
        if not new_name:
            return False

        existing_playlist = self.get_playlist(new_name)
        if playlist is None or (
            existing_playlist is not None and existing_playlist is not playlist
        ):
            return False

        playlist.name = new_name
        return True

    def remove_playlist(self, name):
        """Remove a playlist and all songs stored inside it."""
        playlist = self.get_playlist(name)

        if playlist is None:
            return False

        self.playlists.remove(playlist)
        return True

    def sort_playlists(self):
        """Sort all playlists alphabetically by name."""
        self.playlists.sort(
            key=lambda playlist: playlist.name.casefold()
        )

    def find_duplicate_songs(self):
        """
        Find repeated song names across all playlists.

        Return a dictionary containing duplicate song names
        and the names of playlists containing those songs.
        """
        song_occurrences = {}

        for playlist in self.playlists:
            for song in playlist.songs:
                song_key = song.name.casefold()

                if song_key not in song_occurrences:
                    song_occurrences[song_key] = {
                        "song_name": song.name,
                        "playlists": []
                    }

                song_occurrences[song_key]["playlists"].append(
                    playlist.name
                )

        duplicates = {}

        for song_key, details in song_occurrences.items():
            if len(details["playlists"]) > 1:
                duplicates[details["song_name"]] = list(
                    dict.fromkeys(details["playlists"])
                )

        return duplicates

    def display_playlists(self):
        """Return all currently stored playlists."""
        return list(self.playlists)
