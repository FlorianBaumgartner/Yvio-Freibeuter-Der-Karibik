# Goldflächen im Layout anlegen (ENIG V6)

An zehn Stellen bleibt das vergoldete Kupfer sichtbar. Dafür müssen Kupferfläche, Öffnung in der Lötstoppmaske und Aussparung im Farbdruck übereinanderliegen. Wenn du die [fertigen ZIPs](../pcbs/README.md) bestellst, prüfe die Vorschau anhand der Tabelle unten. Die DXFs brauchst du nur für Änderungen.

## Konturen in Altium importieren

[Gesamtkarte als DXF](Yvio-ENIG-Gesamtkarte.dxf) · Einzelplatinen [UL](Yvio-ENIG-UL.dxf), [UR](Yvio-ENIG-UR.dxf), [BL](Yvio-ENIG-BL.dxf) und [BR](Yvio-ENIG-BR.dxf)

1. [Importiere die DXF](https://www.altium.com/documentation/altium-designer/design-tools-interfacing/autocad-dxf-import-export) aus dem Modellbereich in mm bei 1:1. Auch die Einzeldateien haben ihren Nullpunkt im Kartenkreuz. X zeigt nach rechts und Y nach oben.
2. Lege die beiden DXF-Layer auf getrennte Mechanical Layers. Wandle jede geschlossene Kontur in eine [Solid Region](https://www.altium.com/documentation/altium-designer/pcb/defining-polygons-copper-regions) um.
3. Weise `ENIG_COPPER` dem Top Layer zu und `ENIG_MASK` als [Öffnung](https://www.altium.com/documentation/knowledge-base/altium-designer/how-to-create-custom-soldermask-openings) dem Top Solder. Lass die Pastenmaske leer. Schliesse die temporären Mechanical Layers vom Export aus.
4. Führe den DRC aus. Die Kupferkontur steht auf jeder Seite 0,10 mm über die sichtbare Fläche hinaus. Miss nach Layoutänderungen die Abstände erneut.

## Farbdruck ausrichten

[SVG](Yvio-ENIG.svg) und [Vektor-PDF](Yvio-ENIG-Photoshop.pdf) haben eine Zeichenfläche von 560 × 560 mm. Wähle beim Platzieren als [Photoshop-Smartobjekt](https://helpx.adobe.com/photoshop/desktop/app-integrations/place-illustrator-files-or-pdf-in-photoshop.html) die Media Box. Damit bleibt der Abstand der kleinen Details zum Kartenrand erhalten.

Die sichtbare Fläche entspricht `ENIG_MASK`. Kläre mit dem Fertiger, wie genau er die [Druckfarbe](https://jlcpcb.com/help/article/how-to-design-multi-color-silkscreen-using-easyeda) positionieren kann. Prüfe in der CAM-Vorschau, dass die Farbe bis zum Rand reicht und das Gold frei bleibt.

## Positionen und Abstände in V6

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

Die Abstände gelten für die vergrösserte Kupferkontur. Gemessen wurde gegen die Spulen im DXF sowie Leiterbahnen, Bögen, Vias und Pads im damaligen Layout. Boje und Gefässrand stammen aus V5, die übrigen acht Konturen wurden in V6 nachgezeichnet.

Der Gerber-Testplot in KiCad enthielt zehn gefüllte Kupferflächen und zehn Maskenöffnungen. Für diesen Entwurf sind kein Altium-DRC und kein separater Farbdrucktest dokumentiert.
