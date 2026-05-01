"""Aufgabe 6.1 - Klasse Dao_room mit insert, get, update und delete."""

from bson import ObjectId
from pymongo import MongoClient


class Room:
    def __init__(self, name: str, capacity: int, _id: ObjectId | None = None) -> None:
        self._id = _id
        self.name = name
        self.capacity = capacity

    def to_dict(self) -> dict:
        data = {"name": self.name, "capacity": self.capacity}
        if self._id is not None:
            data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Room":
        return cls(name=data["name"], capacity=data["capacity"], _id=data.get("_id"))


class Dao_room:
    def __init__(self, uri: str = "mongodb://localhost:27017") -> None:
        self.client = MongoClient(uri)
        self.collection = self.client["building"]["rooms"]

    def insert(self, room: Room) -> ObjectId:
        result = self.collection.insert_one(room.to_dict())
        return result.inserted_id

    def get(self, room_id: ObjectId) -> Room | None:
        data = self.collection.find_one({"_id": room_id})
        return Room.from_dict(data) if data else None

    def update(self, room: Room) -> int:
        if room._id is None:
            raise ValueError("Room muss eine _id besitzen, um aktualisiert zu werden.")
        result = self.collection.update_one(
            {"_id": room._id},
            {"$set": {"name": room.name, "capacity": room.capacity}},
        )
        return result.modified_count

    def delete(self, room_id: ObjectId) -> int:
        result = self.collection.delete_one({"_id": room_id})
        return result.deleted_count

    def close(self) -> None:
        self.client.close()


if __name__ == "__main__":
    dao = Dao_room()
    room_id = dao.insert(Room(name="A1", capacity=20))
    print(f"Inserted: {room_id}")

    room = dao.get(room_id)
    print(f"Loaded: {room.name} (capacity={room.capacity})")

    room.capacity = 25
    print(f"Updated rows: {dao.update(room)}")

    print(f"Deleted rows: {dao.delete(room_id)}")
    dao.close()
