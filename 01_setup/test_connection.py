"""Aufgabe 1.2 - Testverbindung zur MongoDB."""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


def main() -> None:
    client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
    try:
        info = client.server_info()
        print("Verbindung erfolgreich.")
        print(f"MongoDB Version: {info['version']}")
        print(f"Datenbanken: {client.list_database_names()}")
    except ConnectionFailure as exc:
        print(f"Verbindung fehlgeschlagen: {exc}")
    finally:
        client.close()


if __name__ == "__main__":
    main()
