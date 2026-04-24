"""Aufgabe 3.5 - Restaurant suchen, auswaehlen und Bewertung hinzufuegen."""

import re
from datetime import datetime

from pymongo import MongoClient
from pymongo.collection import Collection


def search(collection: Collection, name: str, cuisine: str) -> list[dict]:
    query: dict = {}
    if name:
        query["name"] = {"$regex": re.escape(name), "$options": "i"}
    if cuisine:
        query["cuisine"] = {"$regex": re.escape(cuisine), "$options": "i"}
    return list(collection.find(query))


def add_rating(collection: Collection, doc_id, score: int) -> None:
    grade = {
        "date": datetime.now(),
        "grade": "user",
        "score": score,
    }
    collection.update_one({"_id": doc_id}, {"$push": {"grades": grade}})


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["restaurants"]["restaurants"]

    name = input("Name (leer lassen, um zu ignorieren): ").strip()
    cuisine = input("Kueche (leer lassen, um zu ignorieren): ").strip()

    results = search(collection, name, cuisine)
    if not results:
        print("Keine Restaurants gefunden.")
        client.close()
        return

    for index, restaurant in enumerate(results, start=1):
        print(f"{index}. {restaurant['name']} ({restaurant.get('cuisine', '?')})")

    selected_index = int(input("Nummer des Restaurants waehlen: ")) - 1
    selected = results[selected_index]
    score = int(input("Bewertung (Score) eingeben: "))

    add_rating(collection, selected["_id"], score)
    print(f"Bewertung fuer '{selected['name']}' gespeichert.")

    client.close()


if __name__ == "__main__":
    main()
