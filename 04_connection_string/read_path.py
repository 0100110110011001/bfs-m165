"""Aufgabe 4.1 - Inhalt der Umgebungsvariable PATH ausgeben."""

import os


def main() -> None:
    path = os.environ.get("PATH", "")
    if not path:
        print("Die Umgebungsvariable PATH ist nicht gesetzt.")
        return

    separator = ";" if os.name == "nt" else ":"
    for entry in path.split(separator):
        print(entry)


if __name__ == "__main__":
    main()
