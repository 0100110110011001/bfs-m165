"""Aufgabe 8.2 / 8.3 - Alle Polygone der neighborhoods-Collection zeichnen."""

from PIL import Image, ImageDraw
from pymongo import MongoClient

IMAGE_SIZE = (1000, 1000)
PADDING = 20


def collect_bounds(points: list[list[float]]) -> tuple[float, float, float, float]:
    longitudes = [pt[0] for pt in points]
    latitudes = [pt[1] for pt in points]
    return min(longitudes), max(longitudes), min(latitudes), max(latitudes)


def merge_bounds(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> tuple[float, float, float, float]:
    return (
        min(a[0], b[0]),
        max(a[1], b[1]),
        min(a[2], b[2]),
        max(a[3], b[3]),
    )


def project(
    coordinates: list[list[float]],
    bounds: tuple[float, float, float, float],
    size: tuple[int, int],
    padding: int,
) -> list[tuple[float, float]]:
    min_lon, max_lon, min_lat, max_lat = bounds
    width = size[0] - 2 * padding
    height = size[1] - 2 * padding

    span_lon = max_lon - min_lon or 1
    span_lat = max_lat - min_lat or 1

    points = []
    for lon, lat in coordinates:
        x = padding + (lon - min_lon) / span_lon * width
        y = padding + (max_lat - lat) / span_lat * height
        points.append((x, y))
    return points


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    documents = list(client["restaurants"]["neighborhoods"].find())
    if not documents:
        print("Keine Neighborhoods gefunden.")
        client.close()
        return

    polygons: list[list[list[float]]] = []
    bounds: tuple[float, float, float, float] | None = None
    for document in documents:
        coords = document["geometry"]["coordinates"][0]
        polygons.append(coords)
        local_bounds = collect_bounds(coords)
        bounds = local_bounds if bounds is None else merge_bounds(bounds, local_bounds)

    image = Image.new(mode="RGB", size=IMAGE_SIZE, color="white")
    draw = ImageDraw.Draw(image)
    for polygon in polygons:
        projected = project(polygon, bounds, IMAGE_SIZE, PADDING)
        draw.polygon(projected, outline=(0, 0, 0))

    image.show()
    client.close()


if __name__ == "__main__":
    main()
