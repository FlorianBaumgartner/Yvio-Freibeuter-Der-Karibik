# Goldflächen auf dem Spielbrett (ENIG V6)

Zehn kleine Aussparungen in der Lötstoppmaske lassen die vergoldeten Kupferflächen sichtbar. Die beiden oberen Platinen tragen je drei dieser Details, die unteren je zwei. Die Konturen von Boje und Gefässrand stammen aus V5. Die acht übrigen Konturen wurden für V6 anhand der Kartengrafik nachgezeichnet.

[Gesamtkarte als DXF](Yvio-ENIG-Gesamtkarte.dxf) · Einzelplatinen [UL](Yvio-ENIG-UL.dxf), [UR](Yvio-ENIG-UR.dxf), [BL](Yvio-ENIG-BL.dxf) und [BR](Yvio-ENIG-BR.dxf)

| Nr. | Stelle | PCB | Grösste Ausdehnung | Abstand zur Spulenkontur | Abstand zu vorhandenem Kupfer |
| --- | --- | --- | ---: | ---: | ---: |
| 1 | Runder Niet der Kompassrose | UR | 1,45 mm | 90,9 mm | 94,7 mm |
| 2 | Cartagena, rechte Schulterlitze | BL | 1,97 mm | 8,5 mm | 15,9 mm |
| 3 | Camarco, Knopf am Wams | UL | 0,81 mm | 34,7 mm | 41,5 mm |
| 4 | Inseltruhe, Ecke innerhalb des Deckels | UL | 1,73 mm | 53,7 mm | 7,6 mm |
| 5 | Boje, helle Schale um den Stift | UR | 1,54 mm | 13,6 mm | 18,8 mm |
| 6 | Fischernetz, Ring an der Leine | UR | 1,33 mm | 46,9 mm | 39,3 mm |
| 7 | Camarco, Beschlag an der Kiste beim Nordsteg | UL | 2,09 mm | 13,4 mm | 20,6 mm |
| 8 | Prinzapolca, Metallkranz der Winde | BL | 1,56 mm | 5,3 mm | 6,1 mm |
| 9 | Kingstown, Ohrring | BR | 0,66 mm | 62,3 mm | 66,7 mm |
| 10 | Curaçao, obere Lichtkante des Gefässrands | BR | 2,86 mm | 25,8 mm | 32,7 mm |

Die Abstände gelten für die um 0,10 mm pro Seite vergrösserte Kupferkontur. Grundlage der Messung waren die Spulenkonturen im DXF sowie Leiterbahnen, Bögen, Vias und Pads im damaligen Platinenlayout. Nach Änderungen am Layout müssen die Abstände erneut geprüft werden.

## Grafik und Kontrollimport

Die [SVG-Datei](Yvio-ENIG.svg) und das [Vektor-PDF](Yvio-ENIG-Photoshop.pdf) haben eine Zeichenfläche von 560 × 560 mm. Für die Platzierung als [Smartobjekt in Photoshop](https://helpx.adobe.com/photoshop/desktop/app-integrations/place-illustrator-files-or-pdf-in-photoshop.html) die Media Box als Beschnitt verwenden. So bleibt der Bezug zur gesamten Karte erhalten.

Beim Kontrollimport und beim Gerber-Testplot in KiCad waren zehn gefüllte Konturen auf Top Layer und zehn zugehörige Öffnungen auf Top Solder vorhanden. Für diesen Stand sind weder eine Altium-DRC-Prüfung noch ein Farbdrucktest dokumentiert.

## Altium und Farbdruck

- Gesamt-DXF oder die einzelne Datei für UL, UR, BL oder BR im Modellbereich in Millimetern bei 1:1 importieren. Alle Dateien teilen den Nullpunkt im Kartenkreuz. X zeigt nach rechts, Y nach oben. [DXF-Import in Altium](https://www.altium.com/documentation/altium-designer/design-tools-interfacing/autocad-dxf-import-export)
- Die beiden DXF-Layer auf getrennte Mechanical Layers importieren. Jede geschlossene Kontur in eine Solid Region umwandeln. ENIG_COPPER auf Top Layer, ENIG_MASK als Öffnung auf Top Solder. Die Maskenkontur entspricht der sichtbaren Fläche aus SVG und PDF. Keine Pasteöffnung zuweisen. Die temporären mechanischen Konturen aus den Fertigungsausgaben heraushalten. [Regionen aus Konturen](https://www.altium.com/documentation/altium-designer/pcb/defining-polygons-copper-regions), [Maskenöffnungen](https://www.altium.com/documentation/knowledge-base/altium-designer/how-to-create-custom-soldermask-openings)
- DRC nach dem Import ausführen. Für den Farbdruck muss die CAM-Vorschau zeigen, dass das sichtbare Gold frei bleibt und die angrenzende Farbe bis zum vorgesehenen Rand reicht. Die finale Druckaussparung hängt von der bestätigten Registrierungstoleranz des Farbprozesses ab. [JLCPCB-Farbprozess](https://jlcpcb.com/help/article/how-to-design-multi-color-silkscreen-using-easyeda)
