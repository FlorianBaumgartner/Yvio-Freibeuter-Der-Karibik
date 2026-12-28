# Schiffe für den Vollfarbdruck

[JLC3DP · Material und Druckprüfung](../../bestellanleitung.md#schiffe)

![Vier gedruckte Schiffe in Frontansicht](../../references/photos/fleet-front.jpg)

Von links nach rechts stehen die grüne Brigantine, die gelbe Karavelle, die rote Kogge und die blaue Galeone. Die schmale Kante am Fuss des blauen Wellensockels trägt jeweils die Spielerfarbe.

| Flotte von schräg vorne | Delfin, Stern und Drache | Galeone vom Bug | Galeone von der Seite |
| :---: | :---: | :---: | :---: |
| [![Drei Schiffe in Reihe neben der Galeone](../../references/photos/fleet-quarter.jpg)](../../references/photos/fleet-quarter.jpg) | [![Segelmotive der Brigantine, Karavelle und Kogge](../../references/photos/fleet-sails.jpg)](../../references/photos/fleet-sails.jpg) | [![Galeone mit blauen Wimpeln und Muschelmotiv](../../references/photos/galeone-bow.jpg)](../../references/photos/galeone-bow.jpg) | [![Seitliche Ansicht der Galeone mit zwei Segelpaaren](../../references/photos/galeone-side.jpg)](../../references/photos/galeone-side.jpg) |

## Digitale Modelle

![Rendering der vier Schiffsmodelle auf blauen Wellensockeln](fleet-render.jpg)

Im Rendering sind von links nach rechts Kogge, Karavelle, Galeone und Brigantine zu sehen. Die Farbe am Sockel und das Motiv auf dem Segel kennzeichnen jeweils dasselbe Schiff.

### Massstab beim Import

Die Tabelle zeigt die Ausdehnung über alle Eckpunkte der überarbeiteten OBJ-Dateien, jeweils Maximum minus Minimum. Y ist die Höhe einschliesslich Sockel und Wimpel. Bei einem Import mit einer Modelleinheit pro Millimeter ergeben sich die folgenden Masse.

| Schiff | Länge X | Höhe Y | Breite Z |
| --- | ---: | ---: | ---: |
| Kogge | 54,91 mm | 58,90 mm | 41,62 mm |
| Karavelle | 56,44 mm | 53,92 mm | 41,62 mm |
| Galeone | 67,69 mm | 65,90 mm | 41,62 mm |
| Brigantine | 67,03 mm | 57,98 mm | 41,62 mm |

Die gemeinsame Breite von 41,62 mm ist ein guter Vergleichswert beim Import. Für die Passung des Spielsteins ist die Innenkontur des Sockels entscheidend. Die [Profilzeichnung des Spielsteins](../../board/mechanics/Yvio-Spielstein-Seitenprofil.pdf) und die [Beschreibung der Spulenkopplung](../../board/hardware.md) dokumentieren die mechanischen und elektrischen Bezugspunkte.

## Bemalte Prototypen

| Kogge · Drache | Karavelle · Stern | Galeone · Muschel | Brigantine · Delfin |
| :---: | :---: | :---: | :---: |
| ![Rote Kogge mit einem grossen Segel](../../references/photos/kogge-prototype.jpg) | ![Gelbe Karavelle mit zwei Dreieckssegeln](../../references/photos/karavelle-prototype.jpg) | ![Blaue Galeone mit gestaffelten Segeln](../../references/photos/galeone-prototype.jpg) | ![Grüne Brigantine mit Delfin auf dem Segel](../../references/photos/brigantine-prototype.jpg) |

Die Fotos zeigen die Bemalung der Prototypen. Die Farbgebung der Druckmodelle ist in den jeweiligen PNG-Texturen hinterlegt.

## Druckdateien

Für den Vollfarbdruck liegt in [print/](print/) pro Schiff ein ZIP mit Geometrie, Material und Textur. Die erste Version liegt zum Vergleich entpackt in [v1/](v1/).

| Schiff | Überarbeitetes Druckpaket | Frühere Einzeldateien |
| --- | --- | --- |
| Kogge | [ZIP](print/kogge-full-color.zip) | [V1](v1/kogge/) |
| Karavelle | [ZIP](print/karavelle-full-color.zip) | [V1](v1/karavelle/) |
| Galeone | [ZIP](print/galeone-full-color.zip) | [V1](v1/galeone/) |
| Brigantine | [ZIP](print/brigantine-full-color.zip) | [V1](v1/brigantine/) |

Jedes Paket in einen eigenen Ordner entpacken. Die OBJ-Datei lädt über `mtllib` das Material aus der MTL-Datei. Dort zeigt `map_Kd` auf die PNG-Textur. Alle drei Dateien mit ihren ursprünglichen Namen zusammenhalten.

Die überarbeiteten Pakete enthalten bei allen vier Schiffen geänderte OBJ- und PNG-Dateien. Beim Vergleich beide Stände getrennt importieren. Vor dem Druck die Texturansicht und den Massstab prüfen, da OBJ keine verbindliche Längeneinheit vorgibt.
