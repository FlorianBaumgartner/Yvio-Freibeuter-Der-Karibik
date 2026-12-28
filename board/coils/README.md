# Spulen und Spielorte

[Nummerierte Anordnung](gameboard-coil-reference.pdf) · [Zuordnung zu Orten und Waren](coil-mapping.png) · [Markierungen am Brett](coil-markings.jpg)

## Von der Konsole zum Spielfeld

| Platine der Konsole | Nummerierung am Gehäuse | Skizze der Spulenpaare |
| :---: | :---: | :---: |
| ![Kreisförmige Leiterbahnen um vier Kontakte](../../references/photos/console-coil-board.jpg) | ![Papierschablone mit den Positionen 1 bis 20 und Ausschnitten für die Füsse](../../references/photos/console-coil-template.jpg) | ![Handskizze mit fünf kleinen und fünf grossen Spulen und ihren Verbindungen](../../references/photos/coil-pair-sketch.jpg) |

Die vier Füsse und der mittlere Ausschnitt geben der Papierschablone ihre Ausrichtung. Die Skizze zeigt, wie jeweils eine kleine Spule unter der Konsole mit einer grösseren am Spielfeld verbunden ist. Der [Scan](board-scan.pdf) und die [Detailansicht](coil-analysis.png) zeigen die freigelegten Leiterbahnen.

![Links die markierten Felder auf der Karte, rechts die Nummern auf den vier Testplatinen](board-prototype-comparison.jpg)

Die [Tabelle](coil-mapping.png) ordnet zwölf der 20 nummerierten Positionen je einen Hafen oder eine Ware zu. Am linken Rand liegen von oben nach unten Getreide (8), Holz (7), Tabak (6) und Rum (5). Die anderen acht belegten Positionen gehören zu den Häfen.

## Spulenpaare im Nachbau

[Funktionsweise und Konsolenelektronik](../hardware.md) · [Lageplan als SVG](field-map.svg)

Die Konsole hat 20 Spulen. Im Brett für Freibeuter sind zwölf Positionen mit je zwei zusätzlichen Spulen belegt. Die Positionen **2, 4, 12, 13, 14, 17, 19 und 20** bleiben in den vier Layouts frei. Bei einem anderen Yvio-Spiel kann die Belegung anders ausfallen.

![Spielorte mit Positionen der zugehörigen kleinen Spulen in der Mitte](field-map.svg)

Die Koordinaten gelten beim Blick auf die bedruckte Seite. Der Nullpunkt liegt im Schnittpunkt der Fugen. Positive X-Werte zeigen nach rechts, positive Y-Werte nach oben. Alle Werte sind Mittelpunkte in Millimetern, gerundet auf zwei Nachkommastellen. Die Bauteilnummern beginnen auf jeder Platine wieder bei A1.

| Nr. | Feld | Platine | Klein → gross | Klein X / Y | Gross X / Y |
| ---: | --- | :---: | :---: | ---: | ---: |
| 1 | Cartagena | BL | A1 → A2 | -10,80 / -50,87 | -63,00 / -124,00 |
| 3 | Prinzapolca | BL | A3 → A4 | -36,77 / -36,77 | -209,00 / -129,00 |
| 5 | Rum | BL | A5 → A6 | -50,87 / -10,80 | -245,00 / -31,00 |
| 6 | Tabak | UL | A1 → A2 | -50,87 / 10,80 | -245,00 / 28,50 |
| 7 | Holz | UL | A3 → A4 | -34,83 / 18,89 | -245,00 / 85,00 |
| 8 | Getreide | UL | A5 → A6 | -36,77 / 36,77 | -245,00 / 141,50 |
| 9 | Camarco | UL | A7 → A8 | -19,00 / 34,97 | -149,00 / 182,00 |
| 10 | Spring Point | UL | A9 → A10 | -10,80 / 50,87 | -49,00 / 215,00 |
| 11 | Puerto Plata | UR | A1 → A2 | 10,80 / 50,87 | 93,00 / 177,00 |
| 15 | San Juan | UR | A3 → A4 | 50,87 / 10,80 | 191,00 / 112,00 |
| 16 | Kingstown | BR | A1 → A2 | 50,87 / -10,80 | 212,00 / -110,00 |
| 18 | Curaçao | BR | A3 → A4 | 36,77 / -36,77 | 96,10 / -97,24 |

### So ist ein Paar verschaltet

Auf BL gehört A1 zur kleinen und A2 zur grossen Spule von Cartagena. A1 Pin 1 und A2 Pin 2 liegen auf `COIL_1_N`. A1 Pin 2 und A2 Pin 1 liegen auf `COIL_1_P`. Die beiden Spiralen bilden mit den beiden Leiterbahnen einen geschlossenen Kreis. Das Pinmuster ist bei allen zwölf Paaren gleich. P und N bezeichnen die beiden Netze eines Paars.

### Wickelrichtung

[![Freigelegte kleine Spiralen und Leiterbahnpaare im Kartonbrett](coil-analysis.jpg)](../hardware.md#spulen-im-kartonbrett)

Zum Vergleichen die Spiralen von derselben Brettseite aus jeweils von aussen nach innen verfolgen. Bei den fünf grossen Spulen in der [Handskizze](../../references/photos/coil-pair-sketch.jpg) wechselt die Richtung nur teilweise (R, L, R, R, L). Eine feste Abfolge scheint für die Erkennung entbehrlich zu sein. Im Nachbau tragen alle 24 Spiralen den Bibliothekszusatz `Right`. Der [Scan des Kartonbretts und die Beobachtungen zur Wickelrichtung](../hardware.md#spulen-im-kartonbrett) zeigen die Grundlage für diese Einschätzung.

### Masse und Leiterbahnen

| Merkmal der vier Kartenplatinen | Kleine Spule | Grosse Spule |
| --- | --- | --- |
| Position | Unter der Konsole | Unter dem Hafen oder der Ware |
| Altium-Footprint | `PCB Coil_7_Turns (16mm, Right)` | `PCB Coil_4_Turns (35mm, Right)` |
| Nennmass und Windungen | 16 mm, 7 Windungen | 35 mm, 4 Windungen |
| Breite der Leiterbahnen | 0,35 mm | 0,35 mm |
| Rückführung | 2 Vias, Bohrung 0,30 mm | 2 Vias, Bohrung 0,30 mm |

Die Spiralen und die langen Verbindungsleitungen liegen oben. Der innere Anschluss jeder Spirale gelangt über ein Via auf die Rückseite, unter den Windungen hindurch und über ein zweites Via zurück nach oben. Das ergibt 48 Vias für 24 Spiralen. In der Datei `Gerber_BottomLayer.GBL` sind diese kurzen Brücken besonders gut zu erkennen.

### Zuordnung nachprüfen

1. In den [vier Fertigungsarchiven](../pcbs/README.md) jeweils `FlyingProbeTesting.json` öffnen. Die Tabelle `components.rows` enthält Bauteilnummer, X, Y und Drehwinkel. Eine Koordinate in mil entspricht dem Tabellenwert in der Datei mal 0,0254 mm.
2. Unter `pins.rows` die beiden Pins desselben Bauteils suchen. Der Zahlenteil von `COIL_1_N` ergibt beispielsweise die Position 1. Der Ortsname stammt aus der [Belegungstabelle](coil-mapping.png).
3. In der jeweiligen `_ASCII.PcbDoc` unter `RECORD=Component` die Felder `SOURCEDESIGNATOR` und `PATTERN` vergleichen. Vor der Umrechnung der Altium-Koordinaten `ORIGINX` bzw. `ORIGINY` aus `RECORD=Board` abziehen.
4. Die Via-Bohrungen in `Drill_PTH_Through_Via.DRL` zählen. UL hat 20, UR 8, BL 12 und BR 8. Die [Prototyp-Platine](../pcbs/prototype/README.md) gehört zu einem früheren Stand und ist in dieser Summe nicht enthalten.

Der Abgleich bestätigt Positionen, Pinbelegung und Entwurfsmasse. Induktivität, Resonanzfrequenz, Lesereichweite und zulässiger Versatz sind am aufgebauten Brett noch zu messen.

## Dateien bearbeiten

- Die Analyse liegt als [draw.io-Diagramm](coil-analysis.drawio), Illustrator- und Photoshop-Datei vor. Alle drei verwenden den Stamm `coil-analysis`.
- [coils.dxf](coils.dxf) verweist relativ auf [coil-overlay.png](coil-overlay.png). Beide Dateien beim Kopieren im selben Ordner lassen.
- Der einzelne Spulenentwurf liegt als [AI](coil-design.ai) und [DXF](coil-design.dxf) vor.
- [archimedean-spiral.jsx](archimedean-spiral.jsx) in Illustrator 2026 über **Datei → Skripten → Anderes Skript** ausführen. Der offene Bézierpfad wird in Millimetern parametrisiert. Der Durchmesser bezieht sich auf die Pfadmitte. Für die sichtbare Aussenkante kommt etwa eine Strichbreite hinzu.
