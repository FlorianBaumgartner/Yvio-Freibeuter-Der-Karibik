# Yvio – Freibeuter der Karibik

**Projekt abgeschlossen.** Der Nachbau funktioniert an der Yvio-Konsole wie das Original. Auch mit den selbst kopierten [SD-Karten](software/README.md) startet das Spiel und läuft einwandfrei.

Das Spielbrett für die Yvio-Konsole besteht im Nachbau aus vier bedruckten Leiterplatten. Dieses Archiv zeigt den Weg von der Spulenanordnung in der Konsole über den Testaufbau bis zum zusammengesetzten Brett. Dazu kommen die Modelle der vier Schiffe, Druckvorlagen für das Spielmaterial und Untersuchungen zur SD-Karte.

| [Spulen der Konsole](board/coils/README.md) | [Testplatine](board/pcbs/prototype/README.md) | [Zusammengesetztes Brett](board/README.md) |
| :---: | :---: | :---: |
| ![Geöffnete Konsole mit ringförmig angeordneten Spulen](references/photos/console-coil-board.jpg) | ![Einzelne Testplatine mit Farbverlauf und Positionsmarken](references/photos/prototype-test-tile.jpg) | ![Nachbau mit der Yvio-Konsole in der Brettmitte](references/photos/board-assembled.jpg) |

**[Wie die Yvio ein Schiff erkennt](board/hardware.md)** · [Spulenkarte und Koordinaten](board/coils/README.md) · [Original und Nachbau](board/artwork/README.md) · [Schiffsfotos und Druckdateien](components/ships/README.md)

**[Bestellanleitung mit Materialien, Stückzahlen und Upload-Dateien](bestellanleitung.md)** · **[Projektkosten mit Versand und Einfuhr](kosten.md)**

## Vom Schiff zur Konsole

| [Die vier gedruckten Schiffe](components/ships/README.md) | [Zwölf Spulenpaare im Spielbrett](board/coils/README.md) |
| :---: | :---: |
| [![Grüne Brigantine, gelbe Karavelle, rote Kogge und blaue Galeone](references/photos/fleet-front.jpg)](components/ships/README.md) | [![Spulenpositionen unter der Konsole und an den acht Häfen und vier Warenfeldern](board/coils/field-map.svg)](board/coils/README.md) |

Unter jedem der acht Häfen und vier Warenfelder liegt eine grosse Spule. Zwei Leiterbahnen verbinden sie mit einer kleinen Spule unter der Konsole. Die [Hardware-Dokumentation](board/hardware.md) verfolgt diesen Weg am Beispiel Cartagena und zeigt, was sich aus der Elektronik über die Erkennung ableiten lässt.

## Einstieg

| Vorhaben | Hier beginnen |
| --- | --- |
| Das 56 × 56 cm grosse Brett nachvollziehen | [Aufbau und Orientierung](board/README.md) · [Lage aller Spulenpaare](board/coils/field-map.svg) |
| Eine der vier Platinen öffnen | [Altium, EasyEDA und Gerber-Daten](board/pcbs/README.md) |
| Spielmaterial drucken | [Tableaus und Plättchen](components/cardboard/mb-print/README.md) · [Schiffe](components/ships/README.md) · [weitere Teile](components/README.md) |
| Vorlagen mit den Entwürfen vergleichen | [Fotos, Scans und Bildquellen](references/README.md) |
| Die Software untersuchen | [SD-Karten, Spielarchive und ELF-Notizen](software/README.md) |

**Achtung beim Schreiben einer SD-Karte.** Das [macOS-Skript](software/docs/create-freibeuter-sd.md) löscht nach Bestätigung das gesamte ausgewählte Medium. Nur eine leere oder gesicherte Karte verwenden.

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
