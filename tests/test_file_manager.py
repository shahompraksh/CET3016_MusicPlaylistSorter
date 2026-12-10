import unittest
import tempfile
import os

from song import Song
from playlist import Playlist
from file_manager import FileManager


class TestFileManager(unittest.TestCase):

    def setUp(self):
        self.manager = FileManager()

    def test_export_and_import_playlists(self):
        playlist = Playlist("Favourite Songs")
        playlist.add_song(
            Song("Perfect", "Ed Sheeran", "Pop")
        )

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "test.txt")

            self.assertTrue(
                self.manager.export_playlists(
                    [playlist], path
                )
            )

            imported = self.manager.import_playlist(path)

            self.assertEqual(len(imported), 1)
            self.assertEqual(
                imported[0].name, "Favourite Songs"
            )
            self.assertEqual(
                imported[0].songs[0].name, "Perfect"
            )

    def test_export_empty_playlist(self):
        playlist = Playlist("Empty Playlist")

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "empty.txt")

            self.assertTrue(
                self.manager.export_playlists(
                    [playlist], path
                )
            )

            imported = self.manager.import_playlist(path)

            self.assertEqual(len(imported), 1)
            self.assertEqual(len(imported[0].songs), 0)

    def test_import_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "missing.txt")

            imported = self.manager.import_playlist(path)

            self.assertEqual(imported, [])


if __name__ == "__main__":
    unittest.main()
