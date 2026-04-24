"""Aufgabe 5.4 - Auslastungsdaten als Graph anzeigen."""

import matplotlib.pyplot as plt
from pymongo import MongoClient


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["power"]["logs"]

    documents = list(collection.find().sort("timestamp", 1))
    if not documents:
        print("Keine Daten vorhanden.")
        client.close()
        return

    timestamps = [doc["timestamp"] for doc in documents]
    cpu_values = [doc["cpu"] for doc in documents]
    ram_used_pct = [
        doc["ram_used"] / doc["ram_total"] * 100 if doc["ram_total"] else 0
        for doc in documents
    ]

    figure, axis = plt.subplots(figsize=(10, 5))
    axis.plot(timestamps, cpu_values, label="CPU %", color="tab:blue")
    axis.plot(timestamps, ram_used_pct, label="RAM %", color="tab:red")
    axis.set_xlabel("Zeit")
    axis.set_ylabel("Auslastung in %")
    axis.set_title("CPU- und RAM-Auslastung")
    axis.legend()
    figure.autofmt_xdate()
    plt.tight_layout()
    plt.show()

    client.close()


if __name__ == "__main__":
    main()
