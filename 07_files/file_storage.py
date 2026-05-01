"""Aufgabe 7.1 - Files mit GridFS speichern und wiederherstellen.

Beobachtungen:
- GridFS legt zwei Collections an: ``fs.files`` (Metadaten) und ``fs.chunks`` (Rohdaten).
- Die Verbindung zwischen den Documents wird ueber ``files_id`` der Chunks zur
  ``_id`` des Files hergestellt.
- Die Rohdaten werden binaer (BSON Binary, also Bytes) in den Chunks gespeichert.
"""

import sys
from pathlib import Path

import gridfs
from pymongo import MongoClient


def store(fs: gridfs.GridFS, source: Path) -> str:
    with source.open("rb") as f:
        file_id = fs.put(f, filename=source.name)
    return str(file_id)


def restore(fs: gridfs.GridFS, filename: str, target: Path) -> None:
    grid_out = fs.find_one({"filename": filename})
    if not grid_out:
        raise FileNotFoundError(f"File '{filename}' nicht in GridFS gefunden.")
    target.write_bytes(grid_out.read())


def main() -> None:
    if len(sys.argv) != 3:
        print("Aufruf: python file_storage.py <quelldatei> <zieldatei>")
        sys.exit(1)

    source = Path(sys.argv[1])
    target = Path(sys.argv[2])

    client = MongoClient("mongodb://localhost:27017")
    fs = gridfs.GridFS(client["files"])

    file_id = store(fs, source)
    print(f"Gespeichert mit ID: {file_id}")

    restore(fs, source.name, target)
    print(f"Wiederhergestellt nach: {target}")

    client.close()


if __name__ == "__main__":
    main()
