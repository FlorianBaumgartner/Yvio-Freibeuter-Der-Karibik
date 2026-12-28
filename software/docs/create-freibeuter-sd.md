# SD-Karten für Freibeuter der Karibik unter macOS

**Ergebnis im Spielbetrieb.** Die selbst kopierten SD-Karten funktionieren auf der Yvio-Konsole einwandfrei. Das Spiel läuft mit dem fertigen Nachbau wie mit dem Original.

**Datenverlust** · Nach der Bestätigung löscht das [Skript](../scripts/create_yvio_freibeuter_sd.py) den gesamten ausgewählten Datenträger einschliesslich aller Partitionen. Nur eine leere oder gesicherte 4-GB-Testkarte verwenden. Die Originalkarte vor dem Versuch entfernen.

## Frühere Formatierungsversuche

Die folgenden Beobachtungen betreffen einzelne Testkarten aus der Entwicklung.

| Medium | Beobachtung |
| --- | --- |
| Abbild der Originalkarte | 507 379 712 Byte, MBR mit einer FAT16-Partition von rund 507 MB |
| 4-GB-Karte mit FAT32 über die gesamte Kapazität | Von der Konsole nicht erkannt |
| Manuell erstellte FAT16-Partition von 512 MB mit dem Namen `NO NAME` | Ebenfalls nicht erkannt |

Bei einer neuen Kopie prüft das Skript die Dateien. Zum abschliessenden Funktionstest die ausgeworfene Karte in die Yvio-Konsole einsetzen und das Spiel starten.

## Vorbereitung

Voraussetzungen sind macOS, Python ab 3.9, Git LFS und Administratorrechte zum Formatieren und Einhängen der Partition. Die folgenden Befehle starten im Hauptverzeichnis des Repositorys.

```sh
git lfs pull --include="software/archives/freibeuter-extracted.zip"
cd software
python3 scripts/create_yvio_freibeuter_sd.py --help
```

Falls `freibeuter_extracted/` noch nicht existiert, das Archiv im Verzeichnis `software/` entpacken.

```sh
unzip -n archives/freibeuter-extracted.zip
```

Das Archiv enthält bereits den äusseren Ordner. Direkt darin liegen `app.elf`, `menu/`, `osup/`, `pirates/` und `system/`. Für eine separate Extraktion lässt sich der Quellordner mit `--source` angeben.

## Ablauf mit der Testkarte

1. Nur die vorgesehene Testkarte einlegen. Während des Versuchs weder die Karte wechseln noch den Leser abziehen.
2. In `software/` den Befehl `python3 scripts/create_yvio_freibeuter_sd.py` starten.
3. In der Geräteliste Kennung, Name, Grösse und Anschluss prüfen. Die Nummer des gewünschten Eintrags wählen. Enter wählt den Vorschlag. Mit `q` lässt sich die Auswahl abbrechen.
4. In der abschliessenden Übersicht den vollständigen Gerätepfad erneut prüfen. **Enter bricht hier ab.** Nur die Eingabe des angezeigten vollständigen Pfads bestätigt das Löschen. Das Skript prüft die Gerätedaten erneut. Zwei gleichartige Karten können identische Angaben liefern.

Mit `--disk` lässt sich die Kennung des gesamten Mediums vorgeben. Die Bestätigung bleibt erforderlich. Der zulässige Grössenbereich beträgt 3,5 bis 4,5 GB.

## Formatierung und Prüfung

- **Partitionierung** · `diskutil` legt einen MBR und eine 512-MB-FAT16-Partition an. Der verbleibende Platz wird ausdrücklich als frei ausgewiesen, damit macOS die Partition nicht auf die gesamte Kapazität erweitert. Im Versuch führte die grössere Partition zum Fehler `-69850`.
- **Metadaten** · Nach dem automatischen Einhängen kann Spotlight auf das Volume zugreifen. Das Skript hängt die neue Partition deshalb aus, formatiert sie erneut und bindet sie über `mount_msdos` unter `/private/tmp` ein.
- **Kopie** · Beim früheren Kopierverfahren legte macOS zahlreiche AppleDouble-Dateien in `pirates/sounds/de/` an. Das Skript kopiert die Daten jetzt als Bytestrom, vergleicht Dateigrösse und SHA-256-Prüfsumme und entfernt bekannte macOS-Metadaten auf der Zielpartition. Bei fehlenden Rechten kann die Bereinigung eine weitere Administratorbestätigung erfordern.
- **Abschluss** · Das Skript vergleicht die Dateiliste, synchronisiert die Daten, hängt das Volume aus und prüft es mit `diskutil verifyVolume`. Standardmässig wird die Karte anschliessend ausgeworfen. Mit `--no-eject` wird sie erneut privat eingehängt und die Dateiliste nochmals geprüft.

Für den Vergleich mit dem Original sind insbesondere Partitionsgrenzen, FAT16-Bootsektor, Clustergrösse, Volume-ID, Reihenfolge der Verzeichniseinträge, Zeitstempel und Dateiattribute relevant. Auch der Einfluss des Installers und der Yvio-OS-Version ist ungeklärt.
