# Platinen und Fertigungsdaten

[JLCPCB · Material, Masse und Farbdruck](../../bestellanleitung.md#spielbrett)

Jeder Quadrant enthält ein eigenes Altium-Projekt, ein EasyEDA-Projekt, eine PNG-Druckgrafik und ein ZIP mit Gerber-, Bohr- und Farbdruckdaten. Die PNGs haben je nach Quadrant 6734 × 6614 oder 6614 × 6734 Pixel. Beim Zusammensetzen die Platinenkontur und Ausrichtung prüfen. Ein quadratischer Zuschnitt kann die Übergänge verändern.

| Position | Altium | EasyEDA | Fertigungsarchiv |
| --- | --- | --- | --- |
| UL | [PrjPcb](ul/Yvio_FDK_PCB_UL.PrjPcb) | [epro2](ul/Yvio_FDK_PCB_UL.epro2) | [Gerber und Farbdruck](ul/Gerber_Color_Yvio_FDK_PCB_UL.zip) |
| UR | [PrjPcb](ur/Yvio_FDK_PCB_UR.PrjPcb) | [epro2](ur/Yvio_FDK_PCB_UR.epro2) | [Gerber und Farbdruck](ur/Gerber_Color_Yvio_FDK_PCB_UR.zip) |
| BL | [PrjPcb](bl/Yvio_FDK_PCB_BL.PrjPcb) | [epro2](bl/Yvio_FDK_PCB_BL.epro2) | [Gerber und Farbdruck](bl/Gerber_Color_Yvio_FDK_PCB_BL.zip) |
| BR | [PrjPcb](br/Yvio_FDK_PCB_BR.PrjPcb) | [epro2](br/Yvio_FDK_PCB_BR.epro2) | [Gerber und Farbdruck](br/Gerber_Color_Yvio_FDK_PCB_BR.zip) |

## Projekt öffnen

Die `.PrjPcb` lädt Schaltplan, Layout und die lokalen Bibliotheken. Die Datei mit `_ASCII.PcbDoc` ist eine alternative Darstellung des Layouts. Den [Prototyp](prototype/README.md) separat öffnen. Seine mechanische Vorlage gehört zu einem eigenen Arbeitsstand.

## Vor der Fertigung

1. Die [Position auf der Gesamtkarte](../README.md) mit der Druckgrafik und dem Leiterplattenumriss vergleichen.
2. Nach Änderungen die Entwurfsregeln prüfen und die Ausgaben neu erzeugen. Altium, EasyEDA und ZIP werden separat gepflegt.
3. Jedes ZIP in einem eigenen Verzeichnis entpacken. Die internen Dateinamen wiederholen sich. Die beiliegende `How-to-order-PCB.txt` und die Farbvorschau des Fertigers prüfen.
4. Für [ENIG V6](../enig-v6/README.md) die Öffnungen in der Lötstoppmaske und die Aussparungen im Farbdruck kontrollieren.
