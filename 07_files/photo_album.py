"""Aufgabe 7.2 - Fotoalbum: Bilder mit Album-Metadaten in GridFS speichern."""

import sys
from pathlib import Path

import gridfs
from pymongo import MongoClient


def add_photo(fs: gridfs.GridFS, image_path: Path, album: str) -> str:
    with image_path.open("rb") as f:
        file_id = fs.put(f, filename=image_path.name, metadata={"album": album})
    return str(file_id)


def list_albums(fs: gridfs.GridFS) -> list[str]:
    albums: set[str] = set()
    for grid_out in fs.find():
        metadata = grid_out.metadata or {}
        album = metadata.get("album")
        if album:
            albums.add(album)
    return sorted(albums)


def download_album(fs: gridfs.GridFS, album: str, target_dir: Path) -> int:
    target_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for grid_out in fs.find({"metadata.album": album}):
        (target_dir / grid_out.filename).write_bytes(grid_out.read())
        count += 1
    return count


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    fs = gridfs.GridFS(client["photo_album"])

    if len(sys.argv) >= 4 and sys.argv[1] == "add":
        album = sys.argv[2]
        for image in sys.argv[3:]:
            file_id = add_photo(fs, Path(image), album)
            print(f"Hinzugefuegt zu Album '{album}': {image} -> {file_id}")
    elif len(sys.argv) == 4 and sys.argv[1] == "download":
        album = sys.argv[2]
        target = Path(sys.argv[3])
        count = download_album(fs, album, target)
        print(f"{count} Foto(s) aus Album '{album}' heruntergeladen nach {target}.")
    elif len(sys.argv) == 2 and sys.argv[1] == "list":
        for album in list_albums(fs):
            print(album)
    else:
        print("Aufruf:")
        print("  python photo_album.py add <album> <bild> [<bild> ...]")
        print("  python photo_album.py download <album> <ordner>")
        print("  python photo_album.py list")

    client.close()


if __name__ == "__main__":
    main()
