# Yvio-Software

## SD-Karten im Spielbetrieb

Die Yvio-Konsole erkennt die selbst kopierten SD-Karten. «Freibeuter der Karibik» startet damit und läuft auf dem fertigen Nachbau wie auf dem Originalbrett.

## Archivbestand

| Datei | Inhalt |
| --- | --- |
| [freibeuter-1.1-setup.exe](archives/freibeuter-1.1-setup.exe) | Windows-Installer zu Freibeuter der Karibik 1.1 |
| [freibeuter-extracted.zip](archives/freibeuter-extracted.zip) | Entpackte Installationsdaten unter `freibeuter_extracted/`, Quelle für das SD-Skript |
| [freibeuter-card.zip](archives/freibeuter-card.zip) | Separater Dateibestand mit `app.elf`, `pirates/` und `System/` |
| [partytime-card.zip](archives/partytime-card.zip) | Vergleichsmaterial zu Partytime, einschliesslich `party/` und `osup/` |

Die ZIPs enthalten Dateien und Verzeichnisse. Partitionsgrenzen und Bootsektoren einer Originalkarte lassen sich daraus allein nicht ablesen. Die [ELF-Notizen zu Partytime](docs/partytime-elf.md) dokumentieren unter anderem Prüfsummen, Einstiegspunkte und Zeichenketten.

## SD-Karten unter macOS vorbereiten

**Achtung, Datenverlust** · Das [Skript](scripts/create_yvio_freibeuter_sd.py) löscht bei Bestätigung das gesamte gewählte Medium. Es benötigt Python ab 3.9, macOS und für einzelne Schritte Administratorrechte.

Die Hilfe kann aus dem Repository-Hauptverzeichnis ohne eingelegte Karte aufgerufen werden.

```sh
python3 software/scripts/create_yvio_freibeuter_sd.py --help
```

Die [Anleitung zum SD-Skript](docs/create-freibeuter-sd.md) beschreibt das Entpacken, die Geräteprüfung, den Schreibvorgang und den anschliessenden Dateivergleich. Die dort aufgeführten Formatierungsversuche stammen aus der Entwicklung. Entpackte Spielverzeichnisse bleiben lokal.

Die fünf Tests simulieren die Geräteauskunft und blockieren externe Befehle. Sie prüfen die Abbruchbedingungen ohne Zugriff auf eine SD-Karte.

```sh
cd software
python3 -m unittest discover -s tests
```
