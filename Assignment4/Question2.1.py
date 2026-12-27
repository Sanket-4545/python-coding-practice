# Practice question: Playlist class
# Create a Playlist class with two attributes: name and songs.
#  Store the songs in a list.

# Write three methods:
# 1. add_song() — adds a new song to the list.
# 2. count_songs() — returns how many songs are in the list.
# 3. display_songs() — prints all the songs.
# Think about which methods need new information besides self.
#  Start by writing just the def line for add_song().

class Playlist:
    def __init__(self , name , songs):
        self.name = name
        self.songs = songs
    def add_song(self ,songs):
        self.songs.append(songs)
    def count_song(self):
        return len(self.songs)
    def display_songs(self):
        for songs in self.songs:
            print(songs)

s1 = Playlist("Sanket",["Ve haniya", "Oo mahi"])

s1.add_song("Malang")
s1.display_songs()
      