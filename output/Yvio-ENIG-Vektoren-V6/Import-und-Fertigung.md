# Yvio ENIG V6

Zehn einfarbige Gelbgold-Flächen, verteilt auf alle vier Platinen. Oben links und oben rechts liegen je drei Akzente. Unten links und unten rechts liegen je zwei. In V6 sind die übrigen acht Konturen an den unskalierten Ausschnitten der Original-PSD nachgeführt. Die Boje und der Gefässrand stammen aus V5. Die Konturprüfung zeigt Original, V5 und die nachgeführte Fassung nebeneinander.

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

Die Abstände beziehen sich auf die um 0,10 mm pro Seite vergrösserte Kupferkontur. Die Prüfung verwendet die eingezeichneten DXF-Spulenkonturen und die gespeicherten Leiterbahnen, Bögen, Vias und Pads der vier aktuellen PCB-Dateien. Die aktuelle BR-Datei hat den passenden Umriss unten rechts, mit demselben Ursprung im Kartenkreuz wie die übrigen Quadranten.

## Photoshop und SVG

Der Spielfeldstand Yvio_FDK_Gameboard_ENIG_V6.psd enthält das Vektor-PDF eingebettet in der Ebene «ENIG – Goldflächen». Das Smartobjekt liegt bereits pixelgenau auf der 600-ppi-Arbeitsfläche. Das SVG ist die editierbare Vektordatei mit 560 × 560 mm Zeichenfläche. Die PDF hat dieselbe Zeichenfläche. Bei einer erneuten Platzierung aus der PDF die Media Box als Beschnitt verwenden. [Adobe-Anleitung für Vektor-Smartobjekte](https://helpx.adobe.com/photoshop/desktop/app-integrations/place-illustrator-files-or-pdf-in-photoshop.html)

## Fertige Mechanical-PcbDoc

Die Datei `Yvio_FDK_Mechanical_PCB_V1.0_ENIG_V6.PcbDoc` enthält die Mechanical-Platine mit zehn gefüllten Regionen auf Top Layer und zehn zugehörigen Öffnungen auf Top Solder. Die Kupferflächen haben keine automatische Masken- oder Pasteöffnung. Der Nullpunkt bleibt im Kartenkreuz.

Kontrollimport im Altium-Dateiformat und Gerber-Testplot in KiCad ergaben je zehn gefüllte Konturen für Top Layer und Top Solder. Altium-DRC und Farbdruckprüfung stehen aus.

## Altium und Farbdruck

- Gesamt-DXF oder die einzelne Datei für UL, UR, BL oder BR im Modellbereich in Millimetern bei 1:1 importieren. Alle Dateien teilen den Nullpunkt im Kartenkreuz. X zeigt nach rechts, Y nach oben. [DXF-Import in Altium](https://www.altium.com/documentation/altium-designer/design-tools-interfacing/autocad-dxf-import-export)
- Die beiden DXF-Layer auf getrennte Mechanical Layers importieren. Jede geschlossene Kontur in eine Solid Region umwandeln. ENIG_COPPER auf Top Layer, ENIG_MASK als Öffnung auf Top Solder. Die Maskenkontur entspricht der sichtbaren Fläche aus SVG und PDF. Keine Pasteöffnung zuweisen. Die temporären mechanischen Konturen aus den Fertigungsausgaben heraushalten. [Regionen aus Konturen](https://www.altium.com/documentation/altium-designer/pcb/defining-polygons-copper-regions), [Maskenöffnungen](https://www.altium.com/documentation/knowledge-base/altium-designer/how-to-create-custom-soldermask-openings)
- DRC nach dem Import ausführen. Für den Farbdruck muss die CAM-Vorschau zeigen, dass das sichtbare Gold frei bleibt und die angrenzende Farbe bis zum vorgesehenen Rand reicht. Die finale Druckaussparung hängt von der bestätigten Registrierungstoleranz des Farbprozesses ab. [JLCPCB-Farbprozess](https://jlcpcb.com/help/article/how-to-design-multi-color-silkscreen-using-easyeda)
