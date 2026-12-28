# Spulenpositionen und Leiterbahnen

## Spulenpaare im Nachbau

Miss vom Schnittpunkt der beiden Fugen aus. Schau dabei auf die bedruckte Seite. X zählt nach rechts, Y nach oben. Für Cartagena bei **−63 / −124 mm** gehst du also 63 mm nach links und 124 mm nach unten. Dort liegt die Mitte der grossen Spule.

[![Positionen der zwölf grossen und kleinen Spulen](field-map.svg)](field-map.svg)

Alle Koordinaten sind Mittelpunkte in mm. Die Bauteilnummern beginnen auf jeder Platine wieder bei A1. Verwende deshalb immer das Kürzel der Platine zusammen mit der Bauteilnummer.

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

Von den 20 Positionen der Yvio bleiben bei Freibeuter **2, 4, 12, 13, 14, 17, 19 und 20** frei. Die [Konsolenelektronik](../hardware.md) sitzt über den kleinen Spulen.

### So ist ein Paar verschaltet

Auf BL bilden A1 und A2 den Stromkreis für Cartagena. Alle zwölf Paare folgen demselben Schema. Die Zahl im Netznamen entspricht der Feldnummer in der Tabelle.

| Netz | Kleine Spule A1 | Grosse Spule A2 |
| --- | --- | --- |
| `COIL_1_N` | Pin 1 | Pin 2 |
| `COIL_1_P` | Pin 2 | Pin 1 |

### Masse und Leiterbahnen

| Merkmal der vier Kartenplatinen | Kleine Spule | Grosse Spule |
| --- | --- | --- |
| Position | Unter der Konsole | Unter dem Hafen oder der Ware |
| Altium-Footprint | `PCB Coil_7_Turns (16mm, Right)` | `PCB Coil_4_Turns (35mm, Right)` |
| Nennmass und Windungen | 16 mm, 7 Windungen | 35 mm, 4 Windungen |
| Breite der Leiterbahnen | 0,35 mm | 0,35 mm |
| Rückführung | 2 Vias, Bohrung 0,30 mm | 2 Vias, Bohrung 0,30 mm |

Öffne `Gerber_BottomLayer.GBL`, um die kurzen Brücken unter den Spiralen zu sehen. Der innere Anschluss wechselt durch ein Via auf die Unterseite, läuft unter den Windungen hindurch und kehrt durch das zweite Via nach oben zurück. Die Spiralen und die langen Verbindungen liegen oben.

### Wickelrichtung

[![Freigelegte kleine Spiralen und Leiterbahnpaare im Kartonbrett](coil-analysis.jpg)](../hardware.md#spulen-im-kartonbrett)

Verfolge jede Spirale von aussen nach innen und schau dabei immer auf dieselbe Brettseite. In der [Skizze](../../references/photos/coil-pair-sketch.jpg) des [Kartonbretts](../hardware.md#spulen-im-kartonbrett) steht R, L, R, R, L. Im Nachbau haben alle 24 Footprints die Richtung `Right`. Ein Wechsel ist für die [Erkennung in diesem Aufbau](../hardware.md#ergebnis-im-spielbetrieb) nicht nötig.

## Positionen mit der Schablone vergleichen

| Platine der Konsole | Nummerierung am Gehäuse | Skizze der Spulenpaare |
| :---: | :---: | :---: |
| ![Kreisförmige Leiterbahnen um vier Kontakte](../../references/photos/console-coil-board.jpg) | ![Papierschablone mit den Positionen 1 bis 20 und Ausschnitten für die Füsse](../../references/photos/console-coil-template.jpg) | ![Handskizze mit fünf kleinen und fünf grossen Spulen und ihren Verbindungen](../../references/photos/coil-pair-sketch.jpg) |

Richte die [nummerierte Schablone](gameboard-coil-reference.pdf) an den vier Füssen und am mittleren Ausschnitt aus. Der [Scan](board-scan.pdf) und die [Detailansicht](coil-analysis.png) zeigen die Leiterbahnen im Karton. Vergleiche die [Markierungen](coil-markings.jpg) mit der [Zuordnung der Spielorte](coil-mapping.png). Die vier Waren am linken Rand haben von oben nach unten die Nummern 8, 7, 6 und 5.

![Links die markierten Felder auf der Karte, rechts die Nummern auf den vier Testplatinen](board-prototype-comparison.jpg)

## Gerber und Altium abgleichen

1. Öffne `FlyingProbeTesting.json` in jedem der [vier ZIPs](../pcbs/README.md). Unter `components.rows` stehen Bauteilnummer, X, Y und Drehwinkel. Multipliziere die Koordinaten in mil mit 0,0254 für mm.
2. Suche unter `pins.rows` beide Pins und lies die Nummer aus dem Netznamen ab. Vergleiche sie mit der Tabelle oben.
3. Suche in `_ASCII.PcbDoc` nach `RECORD=Component`. `SOURCEDESIGNATOR` und `PATTERN` geben Bauteil und Footprint an. Zieh vor der Umrechnung `ORIGINX` und `ORIGINY` aus `RECORD=Board` von den jeweiligen Koordinaten ab.
4. Zähle in `Drill_PTH_Through_Via.DRL` die Bohrungen. UL hat 20, UR 8, BL 12 und BR 8. Das ergibt 48 Vias für 24 Spiralen. Die [Testplatine](../pcbs/prototype/README.md) hat ein eigenes Layout.

Für Induktivität, Resonanzfrequenz, Lesereichweite und zulässigen Versatz liegen keine Messwerte vor.

## Spulen zeichnen

- Öffne [coil-analysis.drawio](coil-analysis.drawio) für die Skizze. Gleichnamige Dateien gibt es für Illustrator und Photoshop.
- Lass [coils.dxf](coils.dxf) und [coil-overlay.png](coil-overlay.png) im selben Ordner, damit die relative Bildverknüpfung funktioniert.
- Für eine einzelne Spirale gibt es [AI](coil-design.ai) und [DXF](coil-design.dxf). In Illustrator 2026 kannst du über **Datei → Skripten → Anderes Skript** mit [archimedean-spiral.jsx](archimedean-spiral.jsx) einen offenen Bézierpfad in mm erzeugen. Der Durchmesser gilt für die Pfadmitte. Der Aussendurchmesser ist etwa eine Strichbreite grösser.
