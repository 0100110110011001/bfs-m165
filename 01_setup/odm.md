# Aufgabe 1.1 - ODM

## Was ist ODM?

ODM steht fuer **Object Document Mapper**.

Aehnlich wie ein ORM (Object Relational Mapper) fuer relationale Datenbanken,
stellt ein ODM eine Abstraktion fuer dokumentenbasierte NoSQL-Datenbanken wie MongoDB bereit.

## Aufgaben

Ein ODM wandelt Dokumente einer NoSQL-Datenbank automatisch in Objekte einer
objektorientierten Sprache um – und umgekehrt.

Typische Aufgaben eines ODM:

- Abbildung von Klassen/Objekten auf BSON/JSON-Dokumente
- Festlegung von Schemata und Datentypen durch Klassen
- Ueberpruefung der Daten vor dem Speichern
- Bereitstellung einfacher CRUD-Methoden (Create, Read, Update, Delete)
- Verwaltung von Dokumentverknuepfungen und Beziehungen

## Bekannte ODM-Bibliotheken

| Sprache | Bibliothek |
| --- | --- |
| Python | MongoEngine, Beanie, ODMantic |
| C# / .NET | MongoDB.Entities, MongoFramework |
| JavaScript | Mongoose |
