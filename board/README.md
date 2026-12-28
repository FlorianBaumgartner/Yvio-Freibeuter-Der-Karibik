# Spielbrett zusammenbauen

Leg die [vier Platinen](../bestellanleitung.md#spielbrett) mit der Karte nach oben auf eine ebene Fläche. Das fertige Brett misst 560 × 560 mm. Jedes Viertel enthält seine eigenen Spulen. Zwischen den Teilen gibt es keine Kabel oder Lötstellen.

## Orientierung

| Oben links · UL | Oben rechts · UR |
| --- | --- |
| Getreide, Holz und Tabak am linken Rand | Kompassrose in der rechten Ecke |
| **Unten links · BL** | **Unten rechts · BR** |
| Rum und das Yvio-Logo am linken Rand | Kingstown und Curaçao |

1. Richte die vier Ecken mit dem Strudel aufeinander aus. Setz die Nasen von oben in die Aussparungen. Die Platinen müssen flach nebeneinander liegen.
2. Prüfe die Fugen. Rechts läuft die waagrechte Fuge zwischen San Juan und Kingstown. Links liegen Tabak und Rum direkt über und unter der Fuge.
3. Setz die Yvio auf den Strudel. Die beiden [enger beieinanderliegenden Löcher](mechanics/README.md#löcher-für-die-konsolenfüsse) gehören nach oben (64 mm Abstand, unten 126 mm). Wenn die Konsole wackelt, prüfe zuerst die Fugen und den Sitz der Füsse.

| Gesamtansicht | Übergang zwischen UR und BR |
| :---: | :---: |
| ![Das bedruckte Brett mit aufgesetzter Konsole](../references/photos/board-assembled.jpg) | ![Fuge im blauen Meer oberhalb der Figur von Kingstown](../references/photos/board-kingstown-joint.jpg) |

## Erstes Schiff testen

Steck den [Spielstein in den Sockel](../components/ships/README.md#spielsteine-einsetzen). Stell das Schiff im passenden Spielzug auf den Steg des Zielhafens. Für Cartagena liegt die Mitte des Stegs 63 mm links und 124 mm unter der Brettmitte. Der Ortsname steht weiter unten.

Die [Spulenkarte](coils/field-map.svg) zeigt die übrigen Positionen. Wenn die Yvio auf ein Feld nicht reagiert, kannst du [Spielstein und Feld getrennt prüfen](hardware.md#eigene-nachbauten-prüfen).

## Grafik oder Layout ändern

Die [entzerrten Fotos](reconstruction/README.md) verwenden Himmelsrichtungen. Die [Platinenprojekte](pcbs/README.md) benennen die Viertel nach ihrer Lage von oben gesehen.

| Position | Bildausschnitt | Platine |
| --- | --- | --- |
| oben links | [NW](reconstruction/quadrant-nw-28cm-v1.png) | [UL](pcbs/ul/) |
| oben rechts | [NE](reconstruction/quadrant-ne-28cm-v1.png) | [UR](pcbs/ur/) |
| unten links | [SW](reconstruction/quadrant-sw-28cm-v1.png) | [BL](pcbs/bl/) |
| unten rechts | [SE](reconstruction/quadrant-se-28cm-v1.png) | [BR](pcbs/br/) |

Vergleiche beim Verschieben eines Motivs die [Kartengrafik](artwork/README.md) mit den [Spulenkoordinaten](coils/README.md) und der [Brettkontur](mechanics/README.md). Die [Goldflächen](enig-v6/README.md) haben eigene Konturen für Kupfer und Lötstoppmaske.
