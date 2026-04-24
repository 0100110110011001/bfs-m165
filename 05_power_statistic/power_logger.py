"""Aufgabe 5.2 - Auslastung im Sekundentakt in der Datenbank speichern."""

import time

from pymongo import MongoClient

from power import Power


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["power"]["logs"]

    print("Logging der CPU- und RAM-Auslastung gestartet (Strg+C zum Beenden).")
    try:
        while True:
            snapshot = Power()
            collection.insert_one(snapshot.to_dict())
            print(f"{snapshot.timestamp} - CPU {snapshot.cpu}% - RAM {snapshot.ram_used}/{snapshot.ram_total}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Logging beendet.")
    finally:
        client.close()


if __name__ == "__main__":
    main()
