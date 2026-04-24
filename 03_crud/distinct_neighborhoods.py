"""Aufgabe 3.1 - Alle Stadtbezirke der Restaurants ohne Duplikate ausgeben."""

from pymongo import MongoClient


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["restaurants"]["restaurants"]

    boroughs = collection.distinct("borough")
    for borough in sorted(boroughs):
        print(borough)

    client.close()


if __name__ == "__main__":
    main()
