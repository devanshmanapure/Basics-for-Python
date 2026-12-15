#Song Mood Playlist Generator
songs = {
    "Believer": "Energetic",
    "Perfect": "Romantic",
    "Faded": "Sad",
    "Thunder": "Energetic",
    "Photograph": "Romantic"
}
mood = input("Choose mood: ").capitalize()
playlist = []
for song in songs:
    if songs[song] == mood:
        playlist.append(song)
if playlist:
    print("Your playlist:", playlist)
else:
    print("No songs found!")