# Spulen und Spielorte

[Nummerierte Anordnung](gameboard-coil-reference.pdf) · [Zuordnung zu Orten und Waren](coil-mapping.png) · [Markierungen am Brett](coil-markings.jpg)

## Von der Konsole zum Spielfeld

| Platine der Konsole | Nummerierung am Gehäuse | Skizze der Spulenpaare |
| :---: | :---: | :---: |
| ![Kreisförmige Leiterbahnen um vier Kontakte](../../references/photos/console-coil-board.jpg) | ![Papierschablone mit den Positionen 1 bis 20 und Ausschnitten für die Füsse](../../references/photos/console-coil-template.jpg) | ![Handskizze mit fünf kleinen und fünf grossen Spulen und ihren Verbindungen](../../references/photos/coil-pair-sketch.jpg) |

Die vier Füsse und der mittlere Ausschnitt geben der Papierschablone ihre Ausrichtung. Die Skizze zeigt, wie jeweils eine kleine Spule unter der Konsole mit einer grösseren am Spielfeld verbunden ist. Der [Scan](board-scan.pdf) und die [Detailansicht](coil-analysis.png) zeigen die freigelegten Leiterbahnen.

![Links die markierten Felder auf der Karte, rechts die Nummern auf den vier Testplatinen](board-prototype-comparison.jpg)

Die [Tabelle](coil-mapping.png) ordnet zwölf der 20 nummerierten Positionen je einen Hafen oder eine Ware zu. Am linken Rand liegen von oben nach unten Getreide (8), Holz (7), Tabak (6) und Rum (5). Die anderen acht belegten Positionen gehören zu den Häfen.

## Dateien bearbeiten

- Die Analyse liegt als [draw.io-Diagramm](coil-analysis.drawio), Illustrator- und Photoshop-Datei vor. Alle drei verwenden den Stamm `coil-analysis`.
- [coils.dxf](coils.dxf) verweist relativ auf [coil-overlay.png](coil-overlay.png). Beide Dateien beim Kopieren im selben Ordner lassen.
- Der einzelne Spulenentwurf liegt als [AI](coil-design.ai) und [DXF](coil-design.dxf) vor.
- [archimedean-spiral.jsx](archimedean-spiral.jsx) in Illustrator 2026 über **Datei → Skripten → Anderes Skript** ausführen. Der offene Bézierpfad wird in Millimetern parametrisiert. Der Durchmesser bezieht sich auf die Pfadmitte. Für die sichtbare Aussenkante kommt etwa eine Strichbreite hinzu.
