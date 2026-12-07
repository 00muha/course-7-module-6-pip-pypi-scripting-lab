class Song:
    """Represent a song and track a catalog of created songs."""

    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    songs = []

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)
        type(self).songs.append(self)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total number of songs created."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the catalog once."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the catalog once."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment the number of songs associated with a genre."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increment the number of songs associated with an artist."""
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1

    @classmethod
    def all_songs(cls):
        """Return a copy of the songs created so far."""
        return list(cls.songs)