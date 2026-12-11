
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

    # Keep the application at the login prompt while the lockout is active.
    authenticated = False
    while not authenticated:
        username = input("Enter username: ")
        password = input("Enter password: ")
        authenticated = auth.authenticate(username, password)

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Create Playlist")
        print("2. View Playlists")
        print("3. Add Song")
        print("4. Change Song Details")
        print("5. Remove Song")
        print("6. Sort Songs")
        print("7. Shuffle Songs")
        print("8. Sort Playlists")
        print("9. Find Duplicate Songs")
        print("10. Rename Playlist")
        print("11. Delete Playlist")
        print("12. Export Playlists")
        print("13. Import Playlists")
        print("14. Exit")

        choice = input("Choose an option (1-14): ")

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
            name = input("Enter playlist name: ")
            playlist = playlist_manager.get_playlist(name)

            if playlist:
                old_song_name = input("Enter the current song name: ")
                new_song_name = input("Enter the new song name: ")
                singer = input("Enter the new singer: ")
                genre = input("Enter the new genre: ")

                if playlist.update_song(
                    old_song_name, new_song_name, singer, genre
                ):
                    print("Song details updated successfully!")
                else:
                    print("Song not found.")
            else:
                print("Playlist not found.")

        elif choice == "5":
            name = input("Enter playlist name: ")
            playlist = playlist_manager.get_playlist(name)

            if playlist:
                song_name = input("Enter song name to remove: ")
                if playlist.remove_song(song_name):
                    print("Song removed successfully!")
                else:
                    print("Song not found.")
            else:
                print("Playlist not found.")

        elif choice == "6":
            name = input("Enter playlist name: ")
            playlist = playlist_manager.get_playlist(name)

            if playlist:
                playlist.sort_songs()
                print("Songs sorted alphabetically.")
            else:
                print("Playlist not found.")

        elif choice == "7":
            name = input("Enter playlist name: ")
            playlist = playlist_manager.get_playlist(name)

            if playlist:
                playlist.shuffle_songs()
                print("Songs shuffled.")
            else:
                print("Playlist not found.")

        elif choice == "8":
            playlist_manager.sort_playlists()
            print("Playlists sorted alphabetically.")

        elif choice == "9":
            duplicates = playlist_manager.find_duplicate_songs()
            if duplicates:
                print("Duplicate songs found:")
                for song, playlists in duplicates.items():
                    print(f"{song}: {', '.join(playlists)}")
            else:
                print("No duplicate songs found.")

        elif choice == "10":
            old_name = input("Enter current playlist name: ")
            new_name = input("Enter new playlist name: ")

            if playlist_manager.rename_playlist(old_name, new_name):
                print("Playlist renamed successfully!")
            else:
                print("Unable to rename playlist.")

        elif choice == "11":
            name = input("Enter playlist name to delete: ")

            if playlist_manager.remove_playlist(name):
                print("Playlist deleted successfully!")
            else:
                print("Playlist not found.")

        elif choice == "12":
            if file_manager.export_playlists(playlist_manager.playlists):
                print("Playlists exported successfully.")

        elif choice == "13":
            imported_playlists = file_manager.import_playlist("playlists.txt")
            for playlist in imported_playlists:
                if not playlist_manager.get_playlist(playlist.name):
                    playlist_manager.playlists.append(playlist)
            print("Playlists imported successfully.")

        elif choice == "14":
            print("Thank you for using Music Playlist Sorter!")
            break

        else:
            print("Invalid choice. Please select 1-14.")


if __name__ == "__main__":
    main()
