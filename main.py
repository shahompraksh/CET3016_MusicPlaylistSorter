
"""
Main module for the CET3016 Music Playlist Sorter.
"""

from authentication import Authentication
from song import Song
from playlist_manager import PlaylistManager
from file_manager import FileManager


def main():
    """Run the Music Playlist Sorter application."""

    auth = Authentication()
    playlist_manager = PlaylistManager()
    file_manager = FileManager()

    # Load previously saved playlists when the application starts.
    imported_playlists = file_manager.import_playlist("playlists.txt")
    for playlist in imported_playlists:
        playlist_manager.playlists.append(playlist)

    print("=" * 45)
    print("       MUSIC PLAYLIST SORTER")
    print("=" * 45)

    # User authentication
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not auth.authenticate(username, password):
        print("Access denied. Exiting application.")
        return

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Create Playlist")
        print("2. View Playlists")
        print("3. Add Song")
        print("4. Sort Playlists")
        print("5. Find Duplicate Songs")
        print("6. Rename Playlist")
        print("7. Delete Playlist")
        print("8. Export Playlists")
        print("9. Import Playlists")
        print("10. Exit")

        choice = input("Choose an option (1-10): ")

        if choice == "1":
            name = input("Enter playlist name: ")
            if playlist_manager.create_playlist(name):
                print("Playlist created successfully!")
            else:
                print("Playlist already exists.")

        elif choice == "2":
            if not playlist_manager.playlists:
                print("No playlists available.")
            else:
                for playlist in playlist_manager.playlists:
                    print(f"\nPlaylist: {playlist.name}")
                    for song in playlist.display_songs():
                        print(song)

        elif choice == "3":
            name = input("Enter playlist name: ")
            playlist = playlist_manager.get_playlist(name)

            if playlist:
                song_name = input("Enter song name: ")
                singer = input("Enter singer: ")
                genre = input("Enter genre: ")

                playlist.add_song(Song(song_name, singer, genre))
                print("Song added successfully!")
            else:
                print("Playlist not found.")

        elif choice == "4":
            playlist_manager.sort_playlists()
            print("Playlists sorted alphabetically.")

        elif choice == "5":
            duplicates = playlist_manager.find_duplicate_songs()
            if duplicates:
                print("Duplicate songs found:")
                for song, playlists in duplicates.items():
                    print(f"{song}: {', '.join(playlists)}")
            else:
                print("No duplicate songs found.")

        elif choice == "6":
            old_name = input("Enter current playlist name: ")
            new_name = input("Enter new playlist name: ")

            if playlist_manager.rename_playlist(old_name, new_name):
                print("Playlist renamed successfully!")
            else:
                print("Unable to rename playlist.")

        elif choice == "7":
            name = input("Enter playlist name to delete: ")

            if playlist_manager.remove_playlist(name):
                print("Playlist deleted successfully!")
            else:
                print("Playlist not found.")

        elif choice == "8":
            if file_manager.export_playlists(playlist_manager.playlists):
                print("Playlists exported successfully.")

        elif choice == "9":
            imported_playlists = file_manager.import_playlist("playlists.txt")
            for playlist in imported_playlists:
                if not playlist_manager.get_playlist(playlist.name):
                    playlist_manager.playlists.append(playlist)
            print("Playlists imported successfully.")

        elif choice == "10":
            print("Thank you for using Music Playlist Sorter!")
            break

        else:
            print("Invalid choice. Please select 1-10.")


if __name__ == "__main__":
    main()
