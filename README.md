# CET3016 Music Playlist Sorter

## Project Overview
The Music Playlist Sorter is a Python console-based application that allows authenticated users to create and manage music playlists.

## Features
- User authentication with login restrictions
- Create and view playlists
- Add songs with song name, singer and genre
- Change song details
- Remove songs from playlists
- Sort songs alphabetically
- Shuffle songs
- Sort playlists alphabetically
- Find duplicate songs across playlists
- Rename playlists
- Delete playlists
- Import playlists from a text file
- Export playlists to a text file

## Technologies Used
- Python 3
- Object-Oriented Programming
- Python unittest framework
- File handling

## Project Structure
- main.py: Main application and menu
- authentication.py: Authentication and login restrictions
- song.py: Song class
- playlist.py: Playlist operations
- playlist_manager.py: Playlist management
- file_manager.py: Import and export functionality
- tests/: Automated tests
- playlists.txt: Sample playlist data

## Installation

Create a virtual environment:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

## Run Application

    python main.py

## Run Automated Tests

    python -m unittest discover -v

## Check Compilation

    python -m py_compile *.py

## Author
Om Prakash Sah

## Project
CET3016 Enterprise Software Engineering
