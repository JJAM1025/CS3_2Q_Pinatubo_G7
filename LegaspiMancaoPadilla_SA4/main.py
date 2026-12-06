# Jaime Jesus A. Mancao
from Padilla import SongDetails
from Legaspi import Playlist

playlist = Playlist()

while True:
    print("\n--- YOUR PLAYLIST ---")
    userdecision = input("What do you want to do? (add, get, get all, remove, exit): ").lower()

    if userdecision == "add":
        title = input("Enter title: ")
        artist = input("Enter artist: ")
        album = input("Enter album: ")
        duration = input("Enter duration: ")
        language = input("Enter language: ")
        new_song = SongDetails(title, artist, album, duration, language)
        playlist.add(new_song)
        print("Song added!")

    elif userdecision == "get":
        search_title = input("Enter song title to search: ")
        found = playlist.getBy(search_title)
        if found != None:
            print(found.get_details())
        else:
            print("Song not found.")

    elif userdecision == "get all":
        all_songs = playlist.getAll()
        if len(all_songs) == 0:
            print("Playlist is empty.")
        else:
            for s in all_songs:
                print(s)

    elif userdecision == "remove":
        remove_title = input("Enter song title to remove: ")
        removed = playlist.removeBy(remove_title)
        if removed:
            print(f"{remove_title} has been removed!")
        else:
            print("Song not found.")

    elif userdecision == "exit":
        print("Thank you for using our service!")
        break

    else:
        print("Invalid choice, try again.")
