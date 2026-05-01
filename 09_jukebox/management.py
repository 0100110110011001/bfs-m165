"""Aufgabe 9.1 - Jukebox Management: Songs hinzufuegen, aendern und loeschen."""

import re

from bson import ObjectId
from pymongo import MongoClient
from pymongo.collection import Collection


class Song:
    def __init__(
        self,
        name: str,
        artist: str,
        album: str | None = None,
        genre: str | None = None,
        release_year: int | None = None,
        audio_id: ObjectId | None = None,
        _id: ObjectId | None = None,
    ) -> None:
        if not name or not artist:
            raise ValueError("Name und Interpret sind Pflichtfelder.")
        self._id = _id
        self.name = name
        self.artist = artist
        self.album = album
        self.genre = genre
        self.release_year = release_year
        self.audio_id = audio_id

    def to_dict(self) -> dict:
        data = {
            "name": self.name,
            "artist": self.artist,
            "album": self.album,
            "genre": self.genre,
            "release_year": self.release_year,
            "audio_id": self.audio_id,
        }
        if self._id is not None:
            data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Song":
        return cls(
            name=data["name"],
            artist=data["artist"],
            album=data.get("album"),
            genre=data.get("genre"),
            release_year=data.get("release_year"),
            audio_id=data.get("audio_id"),
            _id=data.get("_id"),
        )


def find_songs(collection: Collection, name: str = "", artist: str = "") -> list[Song]:
    query: dict = {}
    if name:
        query["name"] = {"$regex": re.escape(name), "$options": "i"}
    if artist:
        query["artist"] = {"$regex": re.escape(artist), "$options": "i"}
    return [Song.from_dict(doc) for doc in collection.find(query)]


def insert_song(collection: Collection, song: Song) -> ObjectId:
    return collection.insert_one(song.to_dict()).inserted_id


def update_song(collection: Collection, song: Song) -> int:
    if song._id is None:
        raise ValueError("Song ohne _id kann nicht aktualisiert werden.")
    return collection.update_one(
        {"_id": song._id},
        {"$set": {k: v for k, v in song.to_dict().items() if k != "_id"}},
    ).modified_count


def delete_song(collection: Collection, song_id: ObjectId) -> int:
    return collection.delete_one({"_id": song_id}).deleted_count


def select_song(collection: Collection) -> Song | None:
    name = input("Suche Name (leer = ignorieren): ").strip()
    artist = input("Suche Interpret (leer = ignorieren): ").strip()
    songs = find_songs(collection, name, artist)
    if not songs:
        print("Keine Songs gefunden.")
        return None
    for index, song in enumerate(songs, start=1):
        print(f"{index}. {song.name} - {song.artist}")
    choice = int(input("Nummer waehlen: "))
    return songs[choice - 1]


def menu() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["jukebox"]["songs"]

    while True:
        print()
        print("Jukebox Management")
        print("1. Song hinzufuegen")
        print("2. Song aendern")
        print("3. Song loeschen")
        print("0. Beenden")
        choice = input("Auswahl: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            artist = input("Interpret: ").strip()
            album = input("Album (optional): ").strip() or None
            genre = input("Genre (optional): ").strip() or None
            year_input = input("Erscheinungsjahr (optional): ").strip()
            release_year = int(year_input) if year_input else None
            song = Song(name=name, artist=artist, album=album, genre=genre, release_year=release_year)
            song_id = insert_song(collection, song)
            print(f"Song gespeichert: {song_id}")
        elif choice == "2":
            song = select_song(collection)
            if song is None:
                continue
            new_name = input(f"Neuer Name [{song.name}]: ").strip() or song.name
            new_artist = input(f"Neuer Interpret [{song.artist}]: ").strip() or song.artist
            song.name = new_name
            song.artist = new_artist
            updated = update_song(collection, song)
            print(f"Aktualisierte Datensaetze: {updated}")
        elif choice == "3":
            song = select_song(collection)
            if song is None:
                continue
            deleted = delete_song(collection, song._id)
            print(f"Geloeschte Datensaetze: {deleted}")
        elif choice == "0":
            break

    client.close()


if __name__ == "__main__":
    menu()
