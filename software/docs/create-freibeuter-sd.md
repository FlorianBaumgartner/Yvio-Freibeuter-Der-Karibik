# Freibeuter auf eine SD-Karte kopieren (macOS)

Du brauchst eine leere oder gesicherte **4-GB-SD-Karte**, macOS, Python ab 3.9, Git LFS und Administratorrechte. Das [Skript](../scripts/create_yvio_freibeuter_sd.py) schreibt die Spieldateien auf eine neue FAT16-Partition.

> **Datenverlust** – Die Bestätigung löscht den gesamten gewählten Datenträger einschliesslich aller Partitionen. Nimm die Originalkarte heraus. Lass nur die Zielkarte im Leser.

## 1. Spieldateien entpacken

Starte im Hauptverzeichnis des Repositorys. Der erste Befehl lädt das Archiv, der letzte zeigt die Optionen des Skripts an.

```sh
git lfs pull --include="software/archives/freibeuter-extracted.zip"
cd software
unzip -n archives/freibeuter-extracted.zip
python3 scripts/create_yvio_freibeuter_sd.py --help
```

Prüfe, ob `app.elf`, `menu/`, `osup/`, `pirates/` und `system/` direkt in `software/freibeuter_extracted/` liegen. Das ZIP enthält den äusseren Ordner bereits. `unzip -n` behält vorhandene Dateien bei. Für eine andere Extraktion gib mit `--source` den Ordner an, in dem `app.elf` liegt.

## 2. Zielkarte identifizieren

Ruf `diskutil list` einmal ohne Karte und einmal mit eingelegter Zielkarte auf. Vergleiche die Listen. Notiere die Kennung des neu erschienenen **ganzen Datenträgers**, seine Grösse und den Anschluss. Eine Kennung mit Partitionssuffix wie `s1` bezeichnet nur eine Partition.

Das Skript akzeptiert physische Wechselmedien von 3,5 bis 4,5 GB. Wenn mehrere Geräte infrage kommen, brich ab und entferne die übrigen. Zwei baugleiche Karten können in der Geräteauskunft identisch aussehen.

## 3. Kopieren

Bleib in `software/`. Lass die Karte während des gesamten Vorgangs im Leser.

```sh
python3 scripts/create_yvio_freibeuter_sd.py
```

1. Vergleiche Kennung, Name, Kapazität und Anschluss mit deinen Notizen. Wähle die Nummer der Zielkarte. **Enter übernimmt hier den Vorschlag**, `q` bricht ab.
2. Prüfe den vollständigen Gerätepfad in der letzten Übersicht nochmals. **Enter bricht jetzt ab.** Nur die Eingabe des angezeigten vollständigen Pfads bestätigt das Löschen. Das Skript liest die Gerätedaten anschliessend erneut.
3. Warte auf den Abschluss des Dateivergleichs und der Volume-Prüfung. macOS kann dabei nach Administratorrechten fragen.
4. Die Karte wird standardmässig ausgeworfen. Setz sie in die Yvio ein, starte Freibeuter und teste einen Zug auf dem [Spielbrett](../../board/README.md).

Mit `--disk` kannst du die Kennung des ganzen Mediums vorgeben. Die abschliessende Bestätigung bleibt bestehen. `--label` setzt den Volumenamen (Standard `NO NAME`). Mit `--no-eject` hängt das Skript die Partition nach der Prüfung erneut privat ein und vergleicht die Dateiliste. Wirf die Karte in diesem Fall vor dem Herausnehmen selbst aus.

## Was das Skript prüft

| Schritt | Ablauf |
| --- | --- |
| Partitionieren | `diskutil` erstellt einen MBR und eine 512-MB-FAT16-Partition. Der Rest bleibt frei. Beim Versuch mit einer grösseren Partition meldete macOS `-69850`. |
| Einhängen | Nach dem automatischen Einhängen kann Spotlight Dateien anlegen. Das Skript hängt die Partition aus, formatiert sie erneut und bindet sie mit `mount_msdos` unter `/private/tmp` ein. |
| Kopieren | Das Skript kopiert den Inhalt jeder Datei, vergleicht Grösse und SHA-256 und entfernt bekannte macOS-Metadaten. Beim früheren Kopieren entstanden unter `pirates/sounds/de/` viele AppleDouble-Dateien. |
| Abschliessen | Es vergleicht die Dateiliste, synchronisiert die Daten, hängt das Volume aus und startet `diskutil verifyVolume`. |

Der Dateivergleich prüft die Kopie. Ob das Spiel startet, prüfst du anschliessend an der Konsole.

## Frühere Formatierungsversuche

Die selbst kopierten Karten funktionieren im Spiel. Die folgenden Ergebnisse beziehen sich auf einzelne Karten aus der Entwicklung. Aus ihnen lässt sich keine allgemeine Vorgabe für alle Yvio-Karten ableiten.

| Medium | Beobachtung |
| --- | --- |
| Abbild der Originalkarte | 507 379 712 Byte, MBR mit einer FAT16-Partition von rund 507 MB |
| 4-GB-Karte mit FAT32 über die gesamte Kapazität | Von der Konsole nicht erkannt |
| Manuell erstellte FAT16-Partition von 512 MB mit dem Namen `NO NAME` | Ebenfalls nicht erkannt |

Für weitere Vergleiche mit dem Original sind Partitionsgrenzen, Bootsektor, Clustergrösse, Volume-ID, Reihenfolge der Verzeichniseinträge, Zeitstempel und Dateiattribute relevant. Welchen Einfluss der Installer und die Yvio-OS-Version haben, ist offen.
