# Schiffe für den Vollfarbdruck

![Rendering der vier Schiffsmodelle auf blauen Wellensockeln](fleet-render.jpg)

Von links nach rechts sind Kogge, Karavelle, Galeone und Brigantine zu sehen. Die Farbe am Sockel und das Motiv auf dem Segel kennzeichnen jeweils dasselbe Schiff.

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
