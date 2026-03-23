import unittest
from PartA import Artist, Song, Album, Playlist

# Test if objects are instances of correct classes
class TestInstanceChecking(unittest.TestCase):
    
    def test_artist_is_instance(self):
        artist = Artist("Taylor Swift", "December 13, 1989", "United States")
        self.assertIsInstance(artist, Artist)
    
    def test_song_is_instance(self):
        song = Song("Shake It Off", "Taylor Swift", 2014)
        self.assertIsInstance(song, Song)
    
    def test_album_is_instance(self):
        album = Album("1989", "Taylor Swift", 2014)
        self.assertIsInstance(album, Album)
    
    def test_playlist_is_instance(self):
        playlist = Playlist("My Playlist")
        self.assertIsInstance(playlist, Playlist)
    
    def test_artist_is_not_song_instance(self):
        artist = Artist("Taylor Swift", "December 13, 1989", "United States")
        self.assertNotIsInstance(artist, Song)
    
    def test_song_is_not_album_instance(self):
        song = Song("Shake It Off", "Taylor Swift", 2014)
        self.assertNotIsInstance(song, Album)
    
    def test_album_is_not_playlist_instance(self):
        album = Album("1989", "Taylor Swift", 2014)
        self.assertNotIsInstance(album, Playlist)
    
    def test_playlist_is_not_artist_instance(self):
        playlist = Playlist("My Playlist")
        self.assertNotIsInstance(playlist, Artist)

# Test object identity
class TestObjectIdentity(unittest.TestCase):
    
    def test_identical_objects(self):
        artist1 = Artist("Taylor Swift", "December 13, 1989", "United States")
        artist2 = artist1
        self.assertIs(artist1, artist2)
    
    def test_similar_but_not_identical_objects(self):
        artist1 = Artist("Taylor Swift", "December 13, 1989", "United States")
        artist2 = Artist("Taylor Swift", "December 13, 1989", "United States")
        self.assertIsNot(artist1, artist2)

# Test add methods for Album, Playlist, and Artist
class TestAddMethods(unittest.TestCase):
    
    def test_album_add_song(self):
        album = Album("1989", "Taylor Swift", 2014)
        song = album.add_song("Shake It Off", 2014)
        self.assertEqual(len(album.list_of_songs), 1)
        self.assertIn(song, album.list_of_songs)
    
    def test_playlist_add_song(self):
        playlist = Playlist("My Playlist")
        song = Song("Blank Space", "Taylor Swift", 2014)
        playlist.add_song(song)
        self.assertEqual(len(playlist.list_of_songs), 1)
        self.assertIn(song, playlist.list_of_songs)
    
    def test_artist_add_song(self):
        artist = Artist("Taylor Swift", "December 13, 1989", "United States")
        song = Song("Style", "Taylor Swift", 2014)
        artist.add_song(song)
        self.assertEqual(len(artist.list_of_songs), 1)
        self.assertIn(song, artist.list_of_songs)
    
    def test_artist_add_album(self):
        artist = Artist("Taylor Swift", "December 13, 1989", "United States")
        album = Album("1989", "Taylor Swift", 2014)
        artist.add_album(album)
        self.assertEqual(len(artist.list_of_albums), 1)
        self.assertIn(album, artist.list_of_albums)

# Test playlist sorting and shuffling methods
class TestPlaylistSortingMethods(unittest.TestCase):
    
    def test_sort_playlist_ascending(self):
        playlist = Playlist("Test Playlist")
        song1 = Song("Zebra", "Artist", 2020)
        song2 = Song("Apple", "Artist", 2020)
        song3 = Song("Mango", "Artist", 2020)
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.add_song(song3)
        
        playlist.sort_playlist(order='ASC')
        
        self.assertEqual(playlist.list_of_songs[0].song_title, "Apple")
        self.assertEqual(playlist.list_of_songs[1].song_title, "Mango")
        self.assertEqual(playlist.list_of_songs[2].song_title, "Zebra")
    
    def test_sort_playlist_descending(self):
        playlist = Playlist("Test Playlist")
        song1 = Song("Zebra", "Artist", 2020)
        song2 = Song("Apple", "Artist", 2020)
        song3 = Song("Mango", "Artist", 2020)
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.add_song(song3)
        
        playlist.sort_playlist(order='DES')
        
        self.assertEqual(playlist.list_of_songs[0].song_title, "Zebra")
        self.assertEqual(playlist.list_of_songs[1].song_title, "Mango")
        self.assertEqual(playlist.list_of_songs[2].song_title, "Apple")
    
    def test_shuffle_playlist(self):
        playlist = Playlist("Test Playlist")
        song1 = Song("Song 1", "Artist", 2020)
        song2 = Song("Song 2", "Artist", 2020)
        song3 = Song("Song 3", "Artist", 2020)
        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.add_song(song3)
        
        playlist.shuffle_playlist()
        
        self.assertEqual(len(playlist.list_of_songs), 3)


if __name__ == '__main__':
    unittest.main()
