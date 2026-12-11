# CET3016 Music Playlist Sorter

## Project overview

The Music Playlist Sorter is a Python-based application that allows users
to create and manage music playlists. It provides features for adding,
editing, removing, sorting, and shuffling songs, as well as renaming and
deleting playlists and identifying duplicate songs.

## Features

- User authentication
- Create and view playlists
- Add, edit, and remove songs
- Sort and shuffle songs
- Detect duplicate songs
- Rename playlists
- Delete playlists
- Export playlists to a text file
- Import playlists from a text file

## Technologies used

- Python 3
- Object-Oriented Programming (OOP)
- Python unittest framework
- File handling
- Virtual environment

## Project Structure

- main.py: Main application and menu
- authentication.py: User authentication
- song.py: Song class
- playlist.py: Playlist operations
- playlist_manager.py: Playlist management
- file_manager.py: Import and export functionality
- tests/: Automated unit tests
- playlists.txt: Playlist data file

## Installation and setup

Create and activate a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

## Run the Application

```sh
python main.py
```

## Run Automated Tests

```sh
python -m unittest discover -v
```

## Check Python Compilation

```sh
python -m compileall -q .
```

## Author
Deepika Kafle
