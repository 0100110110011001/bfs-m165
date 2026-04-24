"""Aufgabe 3.3 - Geographisch naechstes Restaurant zu 'Le Perigord'."""

from pymongo import MongoClient


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["restaurants"]["restaurants"]

    le_perigord = collection.find_one({"name": "Le Perigord"})
    if not le_perigord:
        print("Restaurant 'Le Perigord' nicht gefunden.")
        client.close()
        return

    coordinates = le_perigord["address"]["coord"]

    nearest = collection.find_one(
        {
            "name": {"$ne": "Le Perigord"},
            "address.coord": {
                "$near": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": coordinates,
                    }
                }
            },
        }
    )

    if nearest:
        print(f"Naechstes Restaurant: {nearest['name']}")
        print(f"Adresse: {nearest['address']}")
    else:
        print("Kein naechstes Restaurant gefunden.")

    client.close()


if __name__ == "__main__":
    main()
