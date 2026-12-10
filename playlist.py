
"""
Playlist module for the CET3016 Music Playlist Sorter.

This module manages songs belonging to an individual playlist.
"""

import random
from song import Song


class Playlist:
    """Represent a playlist containing multiple Song objects."""

    def __init__(self, name):
        """Create a playlist with a name and an empty song collection."""
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add a Song object to the playlist."""
        if not isinstance(song, Song):
            raise TypeError("Only Song objects can be added.")

        self.songs.append(song)
        return True

    def update_song(self, old_name, new_name, new_singer, new_genre):
        """Update the details of a song identified by its current name."""
        for song in self.songs:
            if song.name.casefold() == old_name.casefold():
                song.update_details(new_name, new_singer, new_genre)
                return True

        return False

    def remove_song(self, song_name):
        """Remove a song using its name."""
        for song in self.songs:
            if song.name.casefold() == song_name.casefold():
                self.songs.remove(song)
                return True

        return False

    def display_songs(self):
        """Return all songs in the playlist."""
        return list(self.songs)

    def find_duplicates(self):
        """Identify songs with repeated names within this playlist."""
        seen = set()
        duplicates = []

        for song in self.songs:
            song_name = song.name.casefold()

            if song_name in seen:
                duplicates.append(song)
            else:
                seen.add(song_name)

        return duplicates

    def sort_songs(self):
        """Sort songs alphabetically by song name."""
        self.songs.sort(key=lambda song: song.name.casefold())

    def shuffle_songs(self):
        """Randomly rearrange the songs in the playlist."""
        random.shuffle(self.songs)
