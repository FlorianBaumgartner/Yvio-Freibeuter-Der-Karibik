# Schiffe drucken und Spielsteine einsetzen

Für jedes Schiff brauchst du ein ZIP aus [print/](print/) und einen Yvio-Spielstein in der passenden Farbe. Die ZIPs enthalten jeweils das komplette Modell mit Sockel, Material und Textur. Lade sie einzeln bei [JLC3DP](../../bestellanleitung.md#schiffe) hoch und wähle Millimeter als Einheit.

| Modell | Spielstein | Motiv | ZIP für den Druck | Länge × Höhe × Breite in mm |
| --- | --- | --- | --- | --- |
| Brigantine | Grün | Delfin | [Brigantine](print/brigantine-full-color.zip) | 67,03 × 57,98 × 41,62 |
| Karavelle | Gelb | Stern | [Karavelle](print/karavelle-full-color.zip) | 56,44 × 53,92 × 41,62 |
| Kogge | Rot | Drache | [Kogge](print/kogge-full-color.zip) | 54,91 × 58,90 × 41,62 |
| Galeone | Blau | Muschel | [Galeone](print/galeone-full-color.zip) | 67,69 × 65,90 × 41,62 |

![Vier gedruckte Schiffe in Frontansicht](../../references/photos/fleet-front.jpg)

## Spielsteine einsetzen

1. Halte das Schiff am blauen Sockel und dreh es um. So übst du keinen Druck auf Masten und Wimpel aus.
2. Setz den farblich passenden Stein mit der flachen Unterseite nach aussen in die runde Vertiefung. Am Rand bleibt eine kleine Aussparung frei.
3. Stell das Schiff auf eine ebene Fläche. Wenn es kippt, prüfe, ob der Stein schräg sitzt. Setz das Schiff für den [Funktionstest](../../board/hardware.md#eigene-nachbauten-prüfen) auf einen Steg.

| Gelber Spielstein in der Karavelle | Seitenansicht nach dem Einsetzen |
| :---: | :---: |
| ![Unterseite mit eingesetztem Yvio-Stein und Aussparung im Sockelrand](../../references/photos/karavelle-base-bottom.jpg) | ![Karavelle auf dem Tisch mit gelbem Rand am blauen Sockel](../../references/photos/karavelle-base-side.jpg) |

Die Konsole erkennt den [Spielstein im Sockel](../../board/hardware.md). Der Druck allein enthält keine Elektronik.

## Modell vor dem Druck prüfen

- **Farbe** – Öffne jedes ZIP in einem eigenen Ordner. In der OBJ-Datei verweist `mtllib` auf das Material (MTL), dort verweist `map_Kd` auf die Textur (PNG). Wenn die Vorschau grau bleibt, prüfe die Dateinamen und die beiden Verweise.
- **Grösse** – OBJ legt keine Einheit fest. Die Masse oben gelten für 1 mm pro Modelleinheit in der Reihenfolge X, Y, Z. Y umfasst Sockel und Wimpel. Nach dem Drehen im Slicer kann sich die angezeigte Grösse ändern.
- **Passung** – Die 41,62 mm sind die Aussenbreite des Modells. Vergleiche die Innenkontur des Sockels mit dem [Profil des Spielsteins](../../board/mechanics/Yvio-Spielstein-Seitenprofil.pdf) (maximal 35,5 mm Durchmesser, 10 mm Höhe).

![Rendering der vier Schiffsmodelle auf blauen Wellensockeln](fleet-render.jpg)

Im Rendering stehen von links nach rechts Kogge, Karavelle, Galeone und Brigantine. Die folgenden Fotos zeigen Details des Drucks.

| Flotte von schräg vorne | Delfin, Stern und Drache | Galeone vom Bug | Galeone von der Seite |
| :---: | :---: | :---: | :---: |
| [![Drei Schiffe in Reihe neben der Galeone](../../references/photos/fleet-quarter.jpg)](../../references/photos/fleet-quarter.jpg) | [![Segelmotive der Brigantine, Karavelle und Kogge](../../references/photos/fleet-sails.jpg)](../../references/photos/fleet-sails.jpg) | [![Galeone mit blauen Wimpeln und Muschelmotiv](../../references/photos/galeone-bow.jpg)](../../references/photos/galeone-bow.jpg) | [![Seitliche Ansicht der Galeone mit zwei Segelpaaren](../../references/photos/galeone-side.jpg)](../../references/photos/galeone-side.jpg) |

## Bemalte Prototypen

| Kogge · Drache | Karavelle · Stern | Galeone · Muschel | Brigantine · Delfin |
| :---: | :---: | :---: | :---: |
| ![Rote Kogge mit einem grossen Segel](../../references/photos/kogge-prototype.jpg) | ![Gelbe Karavelle mit zwei Dreieckssegeln](../../references/photos/karavelle-prototype.jpg) | ![Blaue Galeone mit gestaffelten Segeln](../../references/photos/galeone-prototype.jpg) | ![Grüne Brigantine mit Delfin auf dem Segel](../../references/photos/brigantine-prototype.jpg) |

Die erste Version liegt entpackt in [v1/](v1/) für [Kogge](v1/kogge/), [Karavelle](v1/karavelle/), [Galeone](v1/galeone/) und [Brigantine](v1/brigantine/). Für den Vollfarbdruck wurden bei allen vier Schiffen Geometrie und Textur überarbeitet. Verwende dafür die ZIPs oben.
