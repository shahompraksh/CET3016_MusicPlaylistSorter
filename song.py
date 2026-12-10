class Song:
    """
    Represents an individual song in the Music Playlist Sorter.
    """

    def __init__(self, name, singer, genre):
        """Initialise a song with its required details."""
        self.name = name
        self.singer = singer
        self.genre = genre

    def update_details(self, name, singer, genre):
        """Update the song details."""
        self.name = name
        self.singer = singer
        self.genre = genre

    def __str__(self):
        """Return a readable representation of the song."""
        return (
            f"Song: {self.name} | "
            f"Singer: {self.singer} | "
            f"Genre: {self.genre}"
        )
