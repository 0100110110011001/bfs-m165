"""Aufgabe 3.2 - Top 3 Restaurants nach durchschnittlichem Score."""

from pymongo import MongoClient


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")
    collection = client["restaurants"]["restaurants"]

    pipeline = [
        {"$unwind": "$grades"},
        {"$match": {"grades.score": {"$type": "number"}}},
        {
            "$group": {
                "_id": "$name",
                "avg_score": {"$avg": "$grades.score"},
            }
        },
        {"$sort": {"avg_score": -1}},
        {"$limit": 3},
    ]

    for rank, doc in enumerate(collection.aggregate(pipeline), start=1):
        print(f"{rank}. {doc['_id']} - Durchschnitt: {doc['avg_score']:.2f}")

    client.close()


if __name__ == "__main__":
    main()
