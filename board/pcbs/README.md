# Platinen bestellen oder bearbeiten

Für ein Brett brauchst du alle vier ZIPs der letzten Spalte. Lade jedes Paket unverändert mit den [Einstellungen für JLCPCB](../../bestellanleitung.md#spielbrett) hoch. Altium und EasyEDA brauchst du nur für Änderungen.

| Position | Altium | EasyEDA | Fertigungsarchiv |
| --- | --- | --- | --- |
| UL | [PrjPcb](ul/Yvio_FDK_PCB_UL.PrjPcb) | [epro2](ul/Yvio_FDK_PCB_UL.epro2) | [Gerber und Farbdruck](ul/Gerber_Color_Yvio_FDK_PCB_UL.zip) |
| UR | [PrjPcb](ur/Yvio_FDK_PCB_UR.PrjPcb) | [epro2](ur/Yvio_FDK_PCB_UR.epro2) | [Gerber und Farbdruck](ur/Gerber_Color_Yvio_FDK_PCB_UR.zip) |
| BL | [PrjPcb](bl/Yvio_FDK_PCB_BL.PrjPcb) | [epro2](bl/Yvio_FDK_PCB_BL.epro2) | [Gerber und Farbdruck](bl/Gerber_Color_Yvio_FDK_PCB_BL.zip) |
| BR | [PrjPcb](br/Yvio_FDK_PCB_BR.PrjPcb) | [epro2](br/Yvio_FDK_PCB_BR.epro2) | [Gerber und Farbdruck](br/Gerber_Color_Yvio_FDK_PCB_BR.zip) |

## Dateien im ZIP prüfen

Entpacke jedes ZIP in einen eigenen Ordner. Die Dateinamen wiederholen sich bei allen vier Platinen.

| Datei | Kontrolle |
| --- | --- |
| `Gerber_BoardOutlineLayer.GKO` | Aussenkontur mit Nasen, Aussparungen und Loch für den Konsolenfuss |
| `Gerber_TopLayer.GTL` und `Gerber_BottomLayer.GBL` | Spiralen und Verbindungen oben, kurze Brücken unten |
| `Drill_PTH_Through_Via.DRL` | Vier Vias je Spulenpaar |
| `FlyingProbeTesting.json` | [Positionen und Pins der Spulen](../coils/README.md#gerber-und-altium-abgleichen) |
| `Gerber_TopSolderMaskLayer.GTS` | Öffnungen für die [Goldflächen](../enig-v6/README.md) |
| `Fabrication_ColorfulTopSilkscreen.FCTS` | Farbdruck der Karte |

Ein Gerber-Viewer kann die Leiterbahnen korrekt darstellen und trotzdem die Karte ausblenden. Prüfe den Farbdruck in der Vorschau des Fertigers. `How-to-order-PCB.txt` verlinkt dessen Bestellseite.

## Layout ändern

1. Öffne die `.PrjPcb` des gewünschten Viertels in Altium. Sie lädt Schaltplan, Layout und lokale Bibliotheken. Die `_ASCII.PcbDoc` enthält das Layout in Textform. Für EasyEDA verwende die `.epro2`.
2. Vergleiche die PNG-Druckgrafik mit dem Umriss und den [angrenzenden Vierteln](../README.md). Die PNGs messen je nach Ausrichtung 6734 × 6614 oder 6614 × 6734 Pixel. Behalte den rechteckigen Ausschnitt einschliesslich der Nasen bei.
3. Übertrage Änderungen zwischen Altium und EasyEDA von Hand. Prüfe die Designregeln, erzeuge das ZIP neu und kontrolliere die Dateien oben. Ein gespeichertes Projekt aktualisiert den vorhandenen Export nicht automatisch.

Die [Testplatine](prototype/README.md) hat eine eigene Kontur und fünf Spulenpaare. Für das Spiel brauchst du nur die vier Viertel aus der Tabelle.
