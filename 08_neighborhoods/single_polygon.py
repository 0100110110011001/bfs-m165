"""Aufgabe 8.1 - Ein einzelnes Polygon der neighborhoods-Collection zeichnen."""

from PIL import Image, ImageDraw
from pymongo import MongoClient

IMAGE_SIZE = (800, 800)
PADDING = 20


def project(coordinates: list[list[float]], size: tuple[int, int], padding: int) -> list[tuple[float, float]]:
    longitudes = [pt[0] for pt in coordinates]
    latitudes = [pt[1] for pt in coordinates]

    min_lon, max_lon = min(longitudes), max(longitudes)
    min_lat, max_lat = min(latitudes), max(latitudes)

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
    document = client["restaurants"]["neighborhoods"].find_one()
    if not document:
        print("Keine Neighborhood gefunden.")
        client.close()
        return

    raw_coords = document["geometry"]["coordinates"][0]
    points = project(raw_coords, IMAGE_SIZE, PADDING)

    image = Image.new(mode="RGB", size=IMAGE_SIZE, color="white")
    draw = ImageDraw.Draw(image)
    draw.polygon(points, outline=(0, 0, 0))

    image.show()
    client.close()


if __name__ == "__main__":
    main()
