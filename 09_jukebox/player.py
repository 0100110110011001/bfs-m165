"""Aufgabe 9.2 - Jukebox Player: Suchen, Playlist verwalten und abspielen."""

import random
import re
from collections import deque

from pymongo import MongoClient
from pymongo.collection import Collection


def search(collection: Collection, name: str = "", artist: str = "", album: str = "", genre: str = "") -> list[dict]:
    query: dict = {}
    for field, value in {
        "name": name,
        "artist": artist,
        "album": album,
        "genre": genre,
    }.items():
        if value:
            query[field] = {"$regex": re.escape(value), "$options": "i"}
    return list(collection.find(query))


def play(song: dict) -> None:
    print(f"Spiele: {song['name']} - {song['artist']}")


def random_song(collection: Collection) -> dict | None:
    pipeline = [{"$sample": {"size": 1}}]
    cursor = list(collection.aggregate(pipeline))
    return cursor[0] if cursor else None


def menu() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["jukebox"]["songs"]
    playlist: deque[dict] = deque()

    while True:
        print()
        print("Jukebox Player")
        print("1. Suchen und zur Playlist hinzufuegen")
        print("2. Playlist abspielen")
        print("3. Playlist anzeigen")
        print("0. Beenden")
        choice = input("Auswahl: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            artist = input("Interpret: ").strip()
            album = input("Album: ").strip()
            genre = input("Genre: ").strip()
            results = search(collection, name, artist, album, genre)
            if not results:
                print("Keine Songs gefunden.")
                continue
            for index, song in enumerate(results, start=1):
                print(f"{index}. {song['name']} - {song['artist']}")
            selection = input("Nummer waehlen (leer = abbrechen): ").strip()
            if selection:
                playlist.append(results[int(selection) - 1])
                print("Zur Playlist hinzugefuegt.")
        elif choice == "2":
            if not playlist:
                song = random_song(collection)
                if song:
                    play(song)
                else:
                    print("Datenbank ist leer.")
                continue
            while playlist:
                play(playlist.popleft())
        elif choice == "3":
            if not playlist:
                print("Playlist ist leer.")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song['name']} - {song['artist']}")
        elif choice == "0":
            break

    client.close()


if __name__ == "__main__":
    menu()
