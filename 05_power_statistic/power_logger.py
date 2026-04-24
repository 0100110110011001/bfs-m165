"""Aufgabe 5.2 / 5.3 - Auslastung im Sekundentakt loggen, max. 10000 Eintraege."""

import time

from pymongo import MongoClient
from pymongo.collection import Collection

from power import Power

MAX_LOGS = 10000


def trim_logs(collection: Collection, limit: int = MAX_LOGS) -> None:
    total = collection.count_documents({})
    excess = total - limit
    if excess <= 0:
        return
    oldest = collection.find({}, {"_id": 1}).sort("timestamp", 1).limit(excess)
    ids = [doc["_id"] for doc in oldest]
    if ids:
        collection.delete_many({"_id": {"$in": ids}})


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["power"]["logs"]

    print("Logging der CPU- und RAM-Auslastung gestartet (Strg+C zum Beenden).")
    try:
        while True:
            snapshot = Power()
            collection.insert_one(snapshot.to_dict())
            trim_logs(collection)
            print(f"{snapshot.timestamp} - CPU {snapshot.cpu}% - RAM {snapshot.ram_used}/{snapshot.ram_total}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Logging beendet.")
    finally:
        client.close()


if __name__ == "__main__":
    main()
