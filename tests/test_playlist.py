
import unittest

from song import Song
from playlist import Playlist
from playlist_manager import PlaylistManager


class TestMusicPlaylistSorter(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist("Favourite Songs")
        self.manager = PlaylistManager()

    def test_create_playlist(self):
        self.assertTrue(
            self.manager.create_playlist("Pop Music")
        )

    def test_prevent_duplicate_playlist(self):
        self.manager.create_playlist("Pop Music")
        self.assertFalse(
            self.manager.create_playlist("Pop Music")
        )

    def test_add_song(self):
        song = Song("Perfect", "Ed Sheeran", "Pop")
        self.assertTrue(self.playlist.add_song(song))
        self.assertEqual(len(self.playlist.songs), 1)

    def test_remove_song(self):
        self.playlist.add_song(
            Song("Perfect", "Ed Sheeran", "Pop")
        )
        self.assertTrue(self.playlist.remove_song("Perfect"))
        self.assertEqual(len(self.playlist.songs), 0)

    def test_sort_songs(self):
        self.playlist.add_song(
            Song("Perfect", "Ed Sheeran", "Pop")
        )
        self.playlist.add_song(
            Song("Believer", "Imagine Dragons", "Rock")
        )
        self.playlist.sort_songs()

        self.assertEqual(
            [s.name for s in self.playlist.songs],
            ["Believer", "Perfect"]
        )

    def test_duplicate_songs(self):
        self.playlist.add_song(
            Song("Perfect", "Ed Sheeran", "Pop")
        )
        self.playlist.add_song(
            Song("perfect", "Another Singer", "Pop")
        )

        self.assertEqual(
            len(self.playlist.find_duplicates()), 1
        )

    def test_rename_playlist(self):
        self.manager.create_playlist("Old Name")
        self.assertTrue(
            self.manager.rename_playlist("Old Name", "New Name")
        )
        self.assertIsNotNone(
            self.manager.get_playlist("New Name")
        )

    def test_delete_playlist(self):
        self.manager.create_playlist("Test")
        self.assertTrue(self.manager.remove_playlist("Test"))
        self.assertIsNone(self.manager.get_playlist("Test"))


if __name__ == "__main__":
    unittest.main()
