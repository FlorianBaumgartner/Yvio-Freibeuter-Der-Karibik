# SD-Karte für Freibeuter der Karibik

Mit einer funktionierenden Spielkarte kannst du den [Nachbau direkt testen](../board/README.md#erstes-schiff-testen). Auch die selbst kopierten Karten starten auf der Yvio und laufen im Spiel wie das Original.

## Neue Karte unter macOS erstellen

Die [Schritt-für-Schritt-Anleitung](docs/create-freibeuter-sd.md) verwendet eine leere 4-GB-Karte und die Dateien aus `freibeuter-extracted.zip`. Du brauchst macOS, Python ab 3.9 und Administratorrechte für das Formatieren und Einhängen.

**Nach der Bestätigung löscht das [Skript](scripts/create_yvio_freibeuter_sd.py) den gesamten gewählten Datenträger.** Nimm die Originalkarte vorher heraus. Die Hilfe kannst du ohne Karte vom Hauptverzeichnis aus aufrufen.

```sh
python3 software/scripts/create_yvio_freibeuter_sd.py --help
```

## Inhalt der Archive

| Datei | Inhalt |
| --- | --- |
| [freibeuter-1.1-setup.exe](archives/freibeuter-1.1-setup.exe) | Windows-Installer zu Freibeuter der Karibik 1.1 |
| [freibeuter-extracted.zip](archives/freibeuter-extracted.zip) | Entpackte Installationsdaten unter `freibeuter_extracted/`, Quelle für das SD-Skript |
| [freibeuter-card.zip](archives/freibeuter-card.zip) | Separater Dateibestand mit `app.elf`, `pirates/` und `System/` |
| [partytime-card.zip](archives/partytime-card.zip) | Vergleichsmaterial zu Partytime, einschliesslich `party/` und `osup/` |

Das Skript erwartet den Ordner `freibeuter_extracted/` mit `app.elf` und den Unterordnern `menu/`, `osup/`, `pirates/` und `system/`. Es kopiert dessen Inhalt auf die Karte. `freibeuter-card.zip` enthält einen anderen Dateistand. Die ZIPs enthalten weder Bootsektoren noch Partitionsgrenzen.

[Partytime](docs/partytime-elf.md) dient zum Vergleich der Verzeichnisstruktur und der ausführbaren Dateien. Für Freibeuter brauchst du daraus keine Dateien.

## Sicherheitsabfragen testen

Die fünf Tests simulieren die Geräteauskunft und blockieren externe Befehle. Sie laufen ohne SD-Karte und prüfen, wann das Skript abbricht.

```sh
cd software
python3 -m unittest discover -s tests
```
