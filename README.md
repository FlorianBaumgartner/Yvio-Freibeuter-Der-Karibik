# Yvio – Freibeuter der Karibik

Das Spielbrett für die Yvio-Konsole besteht im Nachbau aus vier bedruckten Leiterplatten. Dieses Archiv zeigt den Weg von der Spulenanordnung in der Konsole über den Testaufbau bis zum zusammengesetzten Brett. Dazu kommen die Modelle der vier Schiffe, Druckvorlagen für das Spielmaterial und Untersuchungen zur SD-Karte.

| [Spulen der Konsole](board/coils/README.md) | [Testplatine](board/pcbs/prototype/README.md) | [Zusammengesetztes Brett](board/README.md) |
| :---: | :---: | :---: |
| ![Geöffnete Konsole mit ringförmig angeordneten Spulen](references/photos/console-coil-board.jpg) | ![Einzelne Testplatine mit Farbverlauf und Positionsmarken](references/photos/prototype-test-tile.jpg) | ![Nachbau mit der Yvio-Konsole in der Brettmitte](references/photos/board-assembled.jpg) |

[Original und restaurierte Karte vergleichen](board/artwork/README.md) · [Schiffsmodelle und erste Drucke ansehen](components/ships/README.md)

## Einstieg

| Vorhaben | Hier beginnen |
| --- | --- |
| Das 56 × 56 cm grosse Brett nachvollziehen | [Aufbau und Orientierung](board/README.md) · [Spulenbelegung](board/coils/coil-mapping.png) |
| Eine der vier Platinen öffnen | [Altium, EasyEDA und Gerber-Daten](board/pcbs/README.md) |
| Spielmaterial drucken | [Tableaus und Plättchen](components/cardboard/mb-print/README.md) · [Schiffe](components/ships/README.md) · [weitere Teile](components/README.md) |
| Vorlagen mit den Entwürfen vergleichen | [Fotos, Scans und Bildquellen](references/README.md) |
| Die Software untersuchen | [Archive, ELF-Notizen und SD-Kartenversuch](software/README.md) |

**Projektstand** · Die Fotos zeigen den mechanischen Aufbau. Ein vollständiger Funktionstest aller Häfen und Warenfelder ist noch nicht dokumentiert. Die bisher manuell vorbereitete FAT16-Karte wurde von der Konsole nicht erkannt. Das SD-Werkzeug ist experimentell und löscht bei Bestätigung das gesamte gewählte Medium.

## Dateien lokal öffnen

Für die meisten Texte genügt GitHub. Die Arbeitsdateien belegen zusammen rund 4,2 GiB. Grosse Dateien liegen in Git LFS. Die folgenden Befehle laden beim Klonen zunächst nur die LFS-Dateien für das Spielmaterial. Dafür muss Git LFS installiert sein.

```sh
git lfs install
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/FlorianBaumgartner/Yvio-Freibeuter-Der-Karibik.git
cd Yvio-Freibeuter-Der-Karibik
git lfs pull --include="components/**"
```

Mit `git lfs pull` lassen sich später alle übrigen LFS-Dateien des aktuellen Stands laden. Beginnt eine Bilddatei mit `version https://git-lfs.github.com/spec/v1`, liegt lokal erst der Git-Verweis vor.

## Mitarbeit

Zu einer Messung gehören Gerät, Spielversion, Methode und Ergebnis. Bei geänderten Druckdaten die Quelle und den zugehörigen Export gemeinsam aktualisieren. Ordner und neue eigenständige Dateien verwenden Kleinbuchstaben und Bindestriche. Dateinamen innerhalb verknüpfter CAD-, Grafik- und 3D-Projekte bleiben möglichst erhalten.

## Lizenz

Die eigenen Beiträge zu diesem Projekt stehen unter der [MIT-Lizenz](LICENSE). Dazu gehören die Skripte, die Dokumentation und die selbst erstellten Teile der Zeichnungen, Platinenlayouts und 3D-Modelle. Bei Weitergabe von Kopien oder wesentlichen Teilen müssen der Urheberrechtshinweis und der Lizenztext erhalten bleiben.

Ausgenommen sind die [archivierte Spielsoftware](software/archives/), originale Spielinhalte, [Bilder Dritter](references/images/README.md), fremde Vorlagen und Marken. Für diese Inhalte gelten die Rechte der jeweiligen Inhaber, auch wenn sie in bearbeiteten Dateien enthalten sind.
