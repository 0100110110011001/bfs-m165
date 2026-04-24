"""Aufgabe 3.4 - Restaurant-Suche nach Name und/oder Kueche."""

import re

from pymongo import MongoClient
from pymongo.collection import Collection


def search(collection: Collection, name: str, cuisine: str) -> list[dict]:
    query: dict = {}
    if name:
        query["name"] = {"$regex": re.escape(name), "$options": "i"}
    if cuisine:
        query["cuisine"] = {"$regex": re.escape(cuisine), "$options": "i"}
    return list(collection.find(query))


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["restaurants"]["restaurants"]

    name = input("Name (leer lassen, um zu ignorieren): ").strip()
    cuisine = input("Kueche (leer lassen, um zu ignorieren): ").strip()

    results = search(collection, name, cuisine)
    if not results:
        print("Keine Restaurants gefunden.")
    else:
        for restaurant in results:
            print(f"{restaurant['name']} ({restaurant.get('cuisine', '?')})")

    client.close()


if __name__ == "__main__":
    main()
