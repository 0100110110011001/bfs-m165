"""Aufgabe 2.1 - 2.4 - DB / Collection / Document Explorer."""

from pymongo import MongoClient


def list_databases(client: MongoClient) -> list[str]:
    return client.list_database_names()


def list_collections(client: MongoClient, db_name: str) -> list[str]:
    return client[db_name].list_collection_names()


def list_document_ids(client: MongoClient, db_name: str, col_name: str) -> list[str]:
    return [str(doc["_id"]) for doc in client[db_name][col_name].find({}, {"_id": 1})]


def show_document(client: MongoClient, db_name: str, col_name: str, doc_id: str) -> dict | None:
    from bson import ObjectId

    try:
        oid = ObjectId(doc_id)
    except Exception:
        oid = doc_id
    return client[db_name][col_name].find_one({"_id": oid})


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")

    while True:
        databases = list_databases(client)
        print("Databases")
        for name in databases:
            print(f" - {name}")
        print()
        db_name = input("Select Database: ").strip()
        print()

        collections = list_collections(client, db_name)
        print(db_name)
        print()
        print("Collections")
        for name in collections:
            print(f" - {name}")
        print()
        col_name = input("Select Collection: ").strip()
        print()

        ids = list_document_ids(client, db_name, col_name)
        print(f"{db_name}.{col_name}")
        print()
        print("Documents")
        for doc_id in ids:
            print(f" - {doc_id}")
        print()
        doc_id = input("Select Document: ").strip()
        print()

        document = show_document(client, db_name, col_name, doc_id)
        print(f"{db_name}.{col_name}.{doc_id}")
        print()
        for key, value in document.items():
            if key == "_id":
                continue
            print(f"{key}: {value}")
        print()
        input("Press any button to return")


if __name__ == "__main__":
    main()
