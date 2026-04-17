"""Aufgabe 4.2 - Verbindung zur Cloud-Datenbank mit Connection-String aus ENV."""

import os
import sys

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


def main() -> None:
    uri = os.environ.get("MONGO_URI")
    if not uri:
        print("Umgebungsvariable MONGO_URI ist nicht gesetzt.")
        sys.exit(1)

    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    try:
        info = client.server_info()
        print("Verbindung zur Cloud-Datenbank erfolgreich.")
        print(f"MongoDB Version: {info['version']}")
        print(f"Datenbanken: {client.list_database_names()}")
    except ConnectionFailure as exc:
        print(f"Verbindung fehlgeschlagen: {exc}")
    finally:
        client.close()


if __name__ == "__main__":
    main()
