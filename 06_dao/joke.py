"""Aufgabe 6.2 - Klasse Joke und DAO."""

from bson import ObjectId
from pymongo import MongoClient


class Joke:
    def __init__(
        self,
        text: str,
        category: list[str],
        author: str,
        _id: ObjectId | None = None,
    ) -> None:
        self._id = _id
        self.text = text
        self.category = category
        self.author = author

    def to_dict(self) -> dict:
        data = {"text": self.text, "category": self.category, "author": self.author}
        if self._id is not None:
            data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Joke":
        return cls(
            text=data["text"],
            category=data.get("category", []),
            author=data["author"],
            _id=data.get("_id"),
        )


class Dao_joke:
    def __init__(self, uri: str = "mongodb://localhost:27017") -> None:
        self.client = MongoClient(uri)
        self.collection = self.client["jokes"]["jokes"]

    def insert(self, joke: Joke) -> ObjectId:
        result = self.collection.insert_one(joke.to_dict())
        return result.inserted_id

    def get_category(self, category: str) -> list[Joke]:
        cursor = self.collection.find({"category": category})
        return [Joke.from_dict(doc) for doc in cursor]

    def delete(self, joke_id: ObjectId) -> int:
        result = self.collection.delete_one({"_id": joke_id})
        return result.deleted_count

    def close(self) -> None:
        self.client.close()


if __name__ == "__main__":
    dao = Dao_joke()
    joke = Joke(
        text="Warum nehmen Geister keine Luegen? - Weil man durch sie hindurchsehen kann.",
        category=["geister", "wortspiel"],
        author="anon",
    )
    joke_id = dao.insert(joke)
    print(f"Inserted: {joke_id}")

    for found in dao.get_category("geister"):
        print(f" - {found.text} ({found.author})")

    print(f"Deleted rows: {dao.delete(joke_id)}")
    dao.close()
