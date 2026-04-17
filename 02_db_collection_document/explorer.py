"""Aufgabe 2.1 - 2.7 - DB / Collection / Document Explorer mit Ausnahmebehandlung."""

from bson import ObjectId
from pymongo import MongoClient


def list_databases(client: MongoClient) -> list[str]:
    return client.list_database_names()


def list_collections(client: MongoClient, db_name: str) -> list[str]:
    return client[db_name].list_collection_names()


def list_document_ids(client: MongoClient, db_name: str, col_name: str) -> list[str]:
    return [str(doc["_id"]) for doc in client[db_name][col_name].find({}, {"_id": 1})]


def show_document(client: MongoClient, db_name: str, col_name: str, doc_id: str) -> dict | None:
    try:
        oid = ObjectId(doc_id)
    except Exception:
        oid = doc_id
    return client[db_name][col_name].find_one({"_id": oid})


def select_database(client: MongoClient) -> str | None:
    while True:
        databases = list_databases(client)
        if not databases:
            print("No Database")
            input("Press any button to return")
            return None
        print("Databases")
        for name in databases:
            print(f" - {name}")
        print()
        choice = input("Select Database: ").strip()
        print()
        if choice in databases:
            return choice
        print(f"Datenbank '{choice}' existiert nicht. Bitte erneut waehlen.")
        print()


def select_collection(client: MongoClient, db_name: str) -> str | None:
    while True:
        collections = list_collections(client, db_name)
        print(db_name)
        print()
        if not collections:
            print("No Collection")
            input("Press any button to return")
            return None
        print("Collections")
        for name in collections:
            print(f" - {name}")
        print()
        choice = input("Select Collection: ").strip()
        print()
        if choice in collections:
            return choice
        print(f"Collection '{choice}' existiert nicht. Bitte erneut waehlen.")
        print()


def select_document(client: MongoClient, db_name: str, col_name: str) -> str | None:
    while True:
        ids = list_document_ids(client, db_name, col_name)
        print(f"{db_name}.{col_name}")
        print()
        if not ids:
            print("No Document")
            input("Press any button to return")
            return None
        print("Documents")
        for doc_id in ids:
            print(f" - {doc_id}")
        print()
        choice = input("Select Document: ").strip()
        print()
        if choice in ids:
            return choice
        print(f"Document '{choice}' existiert nicht. Bitte erneut waehlen.")
        print()


def main() -> None:
    client = MongoClient("mongodb://localhost:27017")

    while True:
        db_name = select_database(client)
        if db_name is None:
            continue

        col_name = select_collection(client, db_name)
        if col_name is None:
            continue

        doc_id = select_document(client, db_name, col_name)
        if doc_id is None:
            continue

        document = show_document(client, db_name, col_name, doc_id)
        print(f"{db_name}.{col_name}.{doc_id}")
        print()
        if document:
            for key, value in document.items():
                if key == "_id":
                    continue
                print(f"{key}: {value}")
        print()
        input("Press any button to return")


if __name__ == "__main__":
    main()
