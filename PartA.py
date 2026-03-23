import random

class Artist:
    # Initialize artist with name, dob, country, and empty lists
    def __init__(self, name, DoB, country, list_of_albums=None, list_of_songs=None):
        self.name = name
        self.DoB = DoB
        self.country = country
        if list_of_albums == None:
            self.list_of_albums = []
        else:
            self.list_of_albums = list_of_albums
        if list_of_songs == None:
            self.list_of_songs = []
        else:
            self.list_of_songs = list_of_songs
    
    def display_info(self):
        print(f"\n{'='*60}")
        print(f"ARTIST INFORMATION")
        print(f"{'='*60}")
        print(f"Name: {self.name}")
        print(f"Date of Birth: {self.DoB}")
        print(f"Country: {self.country}")
        print(f"\nAlbums ({len(self.list_of_albums)}):")
        if self.list_of_albums:
            for i, album in enumerate(self.list_of_albums, 1):
                print(f"  {i}. {album.album_title} ({album.year_of_release})")
        else:
            print("  No albums yet")
        print(f"\nSongs ({len(self.list_of_songs)}):")
        if self.list_of_songs:
            for i, song in enumerate(self.list_of_songs, 1):
                print(f"  {i}. {song.song_title} ({song.year_of_release})")
        else:
            print("  No songs yet")
        print(f"{'='*60}\n")
    
    def add_album(self, album):
        self.list_of_albums.append(album)
    
    def add_song(self, song):
        self.list_of_songs.append(song)

class Song:
    def __init__(self, song_title, artist_name, year_of_release):
        self.song_title = song_title
        self.artist_name = artist_name
        self.year_of_release = year_of_release
    
    def display_info(self):
        print(f"\n{'='*60}")
        print(f"SONG INFORMATION")
        print(f"{'='*60}")
        print(f"Title: {self.song_title}")
        print(f"Artist: {self.artist_name}")
        print(f"Year of Release: {self.year_of_release}")
        print(f"{'='*60}\n")

class Album:
    def __init__(self, album_title, artist_name, year_of_release, list_of_songs=None):
        self.album_title = album_title
        self.artist_name = artist_name
        self.year_of_release = year_of_release
        if list_of_songs == None:
            self.list_of_songs = []
        else:
            self.list_of_songs = list_of_songs
    
    def display_info(self):
        print(f"\n{'='*60}")
        print(f"ALBUM INFORMATION")
        print(f"{'='*60}")
        print(f"Album Title: {self.album_title}")
        print(f"Artist: {self.artist_name}")
        print(f"Year of Release: {self.year_of_release}")
        print(f"\nTracks ({len(self.list_of_songs)}):")
        if self.list_of_songs:
            for i, song in enumerate(self.list_of_songs, 1):
                print(f"  {i}. {song.song_title} ({song.year_of_release})")
        else:
            print("  No songs yet")
        print(f"{'='*60}\n")
    
    def add_song(self, title, release_year):
        new_song = Song(title, self.artist_name, release_year)
        self.list_of_songs.append(new_song)
        return new_song

class Playlist:
    # Initialize playlist with title and empty song list
    def __init__(self, playlist_title, list_of_songs=None):
        self.playlist_title = playlist_title
        if list_of_songs == None:
            self.list_of_songs = []
        else:
            self.list_of_songs = list_of_songs
    
    # Add a song to the playlist
    def add_song(self, song):
        self.list_of_songs.append(song)
    
    # Print all songs in the playlist
    def print_all_song(self):
        print(f"\n{'='*60}")
        print(f"PLAYLIST: {self.playlist_title}")
        print(f"{'='*60}")
        if self.list_of_songs:
            print(f"Total Songs: {len(self.list_of_songs)}\n")
            for i, song in enumerate(self.list_of_songs, 1):
                print(f"{i}. {song.song_title} - {song.artist_name} ({song.year_of_release})")
        else:
            print("Playlist is empty")
        print(f"{'='*60}\n")
    
    # Sort by song title in ascending and descending order
    def sort_playlist(self, order='ASC'):
        if order == 'ASC':
            self.list_of_songs.sort(key=lambda song: song.song_title)
            print(f"Playlist '{self.playlist_title}' sorted in ASCENDING order")
        elif order == 'DES':
            self.list_of_songs.sort(key=lambda song: song.song_title, reverse=True)
            print(f"Playlist '{self.playlist_title}' sorted in DESCENDING order")
        else:
            print("Invalid order. Use 'ASC' for ascending or 'DES' for descending")
    
    # Shuffle the playlist randomly
    def shuffle_playlist(self):
        random.shuffle(self.list_of_songs)
        print(f"Playlist '{self.playlist_title}' has been shuffled")

# Demonstration of classes and methods
if __name__ == "__main__":
    taylor_swift = Artist(
        name="Taylor Swift",
        DoB="December 13, 1989",
        country="United States"
    )
    
    album_1989 = Album(
        album_title="1989",
        artist_name="Taylor Swift",
        year_of_release=2014
    )
    
    song1 = Song("Shake It Off", "Taylor Swift", 2014)
    song2 = Song("Blank Space", "Taylor Swift", 2014)
    song3 = Song("Style", "Taylor Swift", 2014)
    
    song4 = album_1989.add_song("Bad Blood", 2014)
    song5 = album_1989.add_song("Wildest Dreams", 2014)
    
    taylor_swift.add_album(album_1989)
    taylor_swift.add_song(song1)
    taylor_swift.add_song(song2)
    taylor_swift.add_song(song3)
    taylor_swift.add_song(song4)
    taylor_swift.add_song(song5)
    
    my_playlist = Playlist("My Favorite Taylor Swift Songs")
    for song in album_1989.list_of_songs:
        my_playlist.add_song(song)
    my_playlist.add_song(song1)
    my_playlist.add_song(song2)
    my_playlist.add_song(song3)
    
    taylor_swift.display_info()
    album_1989.display_info()
    song1.display_info()
    my_playlist.print_all_song()
    my_playlist.sort_playlist(order='ASC')
    my_playlist.print_all_song()
    my_playlist.sort_playlist(order='DES')
    my_playlist.print_all_song()
    my_playlist.shuffle_playlist()
    my_playlist.print_all_song()
