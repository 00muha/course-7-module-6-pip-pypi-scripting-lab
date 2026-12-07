import pytest

from lib.song import Song


@pytest.fixture(autouse=True)
def reset_song_catalog():
    Song.count = 0
    Song.genres = []
    Song.artists = []
    Song.genre_count = {}
    Song.artists_count = {}
    Song.songs = []
    yield
    Song.count = 0
    Song.genres = []
    Song.artists = []
    Song.genre_count = {}
    Song.artists_count = {}
    Song.songs = []


def test_song_creation_tracks_song_details_and_total_count():
    song = Song("Halo", "Beyonce", "Pop")

    assert (song.name, song.artist, song.genre) == ("Halo", "Beyonce", "Pop")
    assert Song.count == 1


def test_song_creation_tracks_unique_artists_and_genres():
    Song("Song One", "Beyonce", "Pop")
    Song("Song Two", "Beyonce", "Pop")
    Song("Song Three", "Jay-Z", "Rap")

    assert Song.artists == ["Beyonce", "Jay-Z"]
    assert Song.genres == ["Pop", "Rap"]


def test_song_creation_tracks_counts_by_artist_and_genre():
    Song("Song One", "Beyonce", "Pop")
    Song("Song Two", "Beyonce", "R&B")
    Song("Song Three", "Jay-Z", "Rap")

    assert Song.count == 3
    assert Song.genre_count == {"Pop": 1, "R&B": 1, "Rap": 1}
    assert Song.artists_count == {"Beyonce": 2, "Jay-Z": 1}


def test_all_songs_returns_created_songs_in_creation_order():
    first = Song("Halo", "Beyonce", "Pop")
    second = Song("99 Problems", "Jay-Z", "Rap")

    assert Song.all_songs() == [first, second]
    assert Song.all_songs() is not Song.songs