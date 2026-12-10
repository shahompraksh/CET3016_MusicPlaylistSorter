cat > README.md <<'EOF'
# CET3016 Music Playlist Sorter

## Project Overview
The Music Playlist Sorter is a Python-based application that allows users
to create and manage music playlists. It provides features for adding,
removing, sorting, renaming and deleting playlists, as well as identifying
duplicate songs.

## Features
- User authentication
- Create and view playlists
- Add and remove songs
- Sort songs alphabetically
- Detect duplicate songs
- Rename playlists
- Delete playlists
- Export playlists to a text file
- Import playlists from a text file

## Technologies Used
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

## Installation and Setup

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

## Run the Application

    python main.py

## Run Automated Tests

    python -m unittest discover -v

## Check Python Compilation

    python -m compileall -q .

## Author
Deepika Kafle
EOF