# Freibeuter der Karibik nachbauen und bestellen

Für ein Spiel werden die vier verschiedenen Brettviertel, je ein Schiff in vier Farben, ein Satz Tableaus und Plättchen sowie eine Bedienauflage benötigt. Das SD-Etikett ist optional. Die Konsole, die elektronisch erkennbaren Spielsteine und eine funktionierende Spielkarte müssen separat vorhanden sein. Die Druckaufträge liefern die mechanischen und grafischen Teile.

| Teil | Anbieter | Material und Ausführung | Bedarf pro Spiel |
| --- | --- | --- | --- |
| [Spielbrett](#spielbrett) | JLCPCB | FR-4, 1,6 mm, 2 Lagen, weisse Lötstoppmaske, ENIG, Mehrfarbdruck | 1 × UL, UR, BL und BR |
| [Schiffe](#schiffe) | JLC3DP | WJP, Full Color Tough Resin, ohne Oberflächenbehandlung | 1 × jedes Modell |
| [Tableaus und Plättchen](#tableaus-und-plättchen) | MB Print | 2 mm Buchbinderkarton, beidseitig bedruckt, matt | je 1 Bogen pro Schnittmuster |
| [Bedienauflage](#bedienauflage) | LCSC | PET 0,125 mm im Konfigurator, ohne Kleber und Laminierung geplant | 1 × blaues Motiv |
| [SD-Etikett](#sd-etikett) | Vograce oder Sticker it | Mattes Vinyl im Vograce-Proof | 1 × pro Karte |

Die Tabelle zeigt den Bedarf für ein Spiel. Die [Kostenübersicht](kosten.md) führt die tatsächlich bestellten Mengen samt Versand, Rabatten und Einfuhr auf. Bei der Folie sind einige Einstellungen nur bis zur Bemusterung belegt.

**Dateien laden.** Nach einem Klon mit übersprungenem Git-LFS-Download die Druckdaten mit `git lfs pull --include="components/panel/print/**"` nachladen. Bei allen Druckaufträgen gilt Massstab 1:1. Die Kontur bestimmt die fertige Grösse. Beschnitt, Seitenrand und Passmarken bleiben ausserhalb des Endformats.

## Spielbrett

[Bei JLCPCB kalkulieren](https://jlcpcb.com/quote) · [Anleitung zum EasyEDA-Mehrfarbdruck](https://jlcpcb.com/help/article/how-to-design-multi-color-silkscreen-using-easyeda) · [Ansicht des aufgebauten Bretts](references/photos/board-assembled.jpg)

**Vier getrennte Artikel anlegen.** Jedes ZIP vollständig und unverändert hochladen. Die internen Dateinamen wiederholen sich. Beim Zusammenkopieren würden sich die Lagen verschiedener Brettviertel überschreiben.

| ZIP | Lage von oben | Aussenmass mit Verbindungsnasen, ca. | Prüfpunkte auf der Karte |
| --- | --- | --- | --- |
| [UL](board/pcbs/ul/Gerber_Color_Yvio_FDK_PCB_UL.zip) | oben links | 285,05 × 280 mm | Getreide, Holz, Tabak, Camarco, Spring Point |
| [UR](board/pcbs/ur/Gerber_Color_Yvio_FDK_PCB_UR.zip) | oben rechts | 280 × 285,05 mm | Puerto Plata, San Juan |
| [BL](board/pcbs/bl/Gerber_Color_Yvio_FDK_PCB_BL.zip) | unten links | 280 × 285,05 mm | Rum, Prinzapolca, Cartagena |
| [BR](board/pcbs/br/Gerber_Color_Yvio_FDK_PCB_BR.zip) | unten rechts | 285,05 × 280 mm | Kingstown, Curaçao |

Die Grundfläche jedes Viertels ist 280 × 280 mm. Die Nasen ragen etwa 5,05 mm über eine Kante hinaus und greifen in die Nachbarplatine. Deshalb ist eine Richtung im Gerber-Umriss grösser. Die zusammengesetzte Karte bleibt 560 × 560 mm gross.

| Einstellung | Auswahl für alle vier Positionen |
| --- | --- |
| Material und Lagen | FR-4, TG135, 2 Layers, 1 oz Aussenkupfer |
| Lieferform | Einzelplatine, ein Motiv pro ZIP, ohne Bestückung |
| Dicke | 1,6 mm |
| PCB Color | White |
| Surface Finish | ENIG, 1 µin Gold |
| Via Covering | Tented |
| Electrical Test | Flying Probe Fully Test |
| Silkscreen Technology | EasyEDA Multi-color Silkscreen, Kartengrafik oben |
| Bestellnummer | Keine aufgedruckte Auftragsnummer, Option zur Entfernung aktivieren |
| Menge im Projekt | Je 5 Stück, insgesamt 20 Platinen für 5 Bretter |

**Vor der Freigabe**

1. In der Vorschau die Verbindungsnasen, die passenden Aussparungen und das runde Loch für den Konsolenfuss prüfen. Ein auf 280 × 280 mm beschnittener Umriss wäre falsch.
2. Prüfen, ob der Farbdruck erkannt wurde. Die ZIPs enthalten unter anderem `Fabrication_ColorfulTopSilkscreen.FCTS`. Wenn nur Kupfer und einfarbiger Bestückungsdruck angezeigt werden, die Farbvorschau beim Fertiger anfordern.
3. Die Karte an den Fugen gedanklich zusammensetzen. Der Strudel liegt in der Mitte, die vier Warenfelder liegen links. Die [Spulenkarte](board/coils/field-map.svg) hilft bei der Orientierung.
4. Die Gerber-Dateien der oberen Lötstoppmaske enthalten in UL und UR je drei, in BL und BR je zwei Flächenregionen. Für die [Goldakzente](board/enig-v6/README.md) in der Fertigungsansicht prüfen, ob dort Kupfer freiliegt und die Druckfarbe es ausspart.

Die Materialwerte stammen aus den Bestelldetails für BL. Beim Übertragen auf die übrigen Viertel die Optionen einzeln prüfen. Vor einer grösseren Serie zuerst die mechanische Passung und die [Erkennung aller zwölf Felder](board/hardware.md) an einem vollständigen Satz prüfen.

## Schiffe

[JLC3DP Vollfarbdruck](https://jlc3dp.com/3d-printing/white-jet-process) · [Upload von Farbmodellen](https://jlc3dp.com/help/article/instructions-for-placing-full-color-printing-orders) · [Fotos und alle Modellmasse](components/ships/README.md)

| Druckpaket | Segelmotiv | Länge × Höhe × Breite in mm |
| --- | --- | --- |
| [Brigantine](components/ships/print/brigantine-full-color.zip) | Grüner Delfin | 67,03 × 57,98 × 41,62 |
| [Karavelle](components/ships/print/karavelle-full-color.zip) | Gelber Stern | 56,44 × 53,92 × 41,62 |
| [Kogge](components/ships/print/kogge-full-color.zip) | Roter Drache | 54,91 × 58,90 × 41,62 |
| [Galeone](components/ships/print/galeone-full-color.zip) | Blaue Muschel | 67,69 × 65,90 × 41,62 |

1. Die vier überarbeiteten ZIPs einzeln hochladen. OBJ, MTL und PNG gehören zusammen. Die Dateien unter `v1/` sind der frühere Stand.
2. Millimeter als Einheit wählen. Die Tabelle gibt die Aussenmasse in den OBJ-Modellachsen an. JLC zeigte im Auftrag abweichende Masse an, bei der Brigantine etwa 58 × 55,3 × 47,8 mm. Die Ursache ist offen. Vor einer Skalierung die Ausrichtung in der Vorschau und die Innenkontur des Sockels prüfen.
3. In der Vorschau die Farbe von Segelmotiv, Wimpel und Sockelrand prüfen. Bei einem grauen Modell erst die Texturverknüpfung klären.
4. Für die ausgeführte Variante **WJP (Resin) → Full Color Tough Resin → Multicolor → No surface finish** wählen. JLC fertigte zwei Exemplare pro Typ, also acht Schiffe. Das ursprünglich angefragte PAC-HP Nylon war damals nicht lieferbar. Für alle vier Modelle fielen [Zuschläge für spezielle Druckstützen](kosten.md#schiffe) an.
5. Die Prüfung des Fertigers für jedes Modell einzeln abwarten. Auf geschlossene Hohlräume, dünne Segelkanten, Masten und Wimpel achten. Eine funktionale Öffnung im Sockel vor Änderungen mit dem [Profil des Spielsteins](board/mechanics/Yvio-Spielstein-Seitenprofil.pdf) abgleichen.

**Erfahrung aus der Dateiprüfung.** JLC empfahl für diesen Auftrag mindestens 1 mm Wandstärke, möglichst 2 mm und bei schlanken Teilen mindestens 2 mm. Die markierten Stellen wurden auf etwa 1 mm hin überarbeitet. Auch danach gab es Warnungen. Für diesen Auftrag wurde das Risiko bei dünnen Stellen um 0,8 mm akzeptiert. Daraus lässt sich keine garantierte Fertigungsgrenze ableiten. Bei einer neuen Bestellung die [aktuellen WJP-Regeln](https://jlc3dp.com/help/article/wjp-products-design-guidelines) und die konkrete Prüfung des Modells heranziehen.

## Tableaus und Plättchen

[MB Print · Tokens / Player Boards](https://mbprint.pl/en/product/tokens/) · [Alle Druckdaten und Vorlagen](components/cardboard/mb-print/README.md)

Zwei Artikel mit **2 mm Buchbinderkarton** und **Finish Matt** anlegen. Das sind zwei verschiedene Schnittmuster. Eine zweiseitige PDF beschreibt jeweils Vorder- und Rückseite desselben Bogens.

| Artikel | Druckmotiv | Schnittlinie | Kontrollansicht | Inhalt eines Bogens |
| --- | --- | --- | --- | --- |
| Tableaus | [Graphics](components/cardboard/mb-print/Yvio_FDK_Tableaus_Graphics.pdf) | [Cut](components/cardboard/mb-print/Yvio_FDK_Tableaus_Cut.pdf) | [PDF](components/cardboard/mb-print/Yvio_FDK_Tableaus.pdf) | 4 Tableaus à 130 × 200 mm, Rückseite blau |
| Plättchen | [Graphics](components/cardboard/mb-print/Yvio_FDK_Tokens_Graphics.pdf) | [Cut](components/cardboard/mb-print/Yvio_FDK_Tokens_Cut.pdf) | [PDF](components/cardboard/mb-print/Yvio_FDK_Tokens.pdf) | 263 Teile einschliesslich Münzen |

- **Format.** Die PDF-Seiten messen ca. 336,35 × 493,35 mm einschliesslich Vorlagenrand. Der innere Rahmen misst 310 × 467 mm. Die [Originalvorlage](components/cardboard/mb-print/szablon_zetony.pdf) beibehalten. Automatische Anpassung an A3 würde alle Teile verkleinern.
- **Schnittkontrolle.** Der Plättchenbogen enthält 186 Kreise mit 18 mm Durchmesser, 18 Ovale mit 12 × 18 mm, 23 Quadrate mit 15 mm Kantenlänge und je 18 Rechtecke mit 12 × 17 und 20 × 15 mm. Zum Prüfen nur die zweite Schnittseite horizontal spiegeln und über die erste legen. Die Konturen decken sich. Die gelieferten Druckseiten sind bereits angeordnet. Zahlen und Symbole müssen auf beiden Seiten lesbar bleiben.
- **Übermittlung.** Pro Artikel die beiden zugehörigen PDFs für Motiv und Schnitt zusammen bereitstellen. Die kombinierte Ansicht dient der Kontrolle. Im Projekt wurden die Daten über je einen Transferlink übergeben. MB Print prüfte die Dateien vor der Zahlungsaufforderung. Der Status `On hold` trat in diesem Schritt auf.
- **Stückzahl.** Im damaligen Auftrag standen zwei Bögen mit einem und ein Bogen mit dem anderen Schnittmuster. Die Zuordnung der damaligen Transferlinks ist nicht eindeutig. Für einen vollständigen Satz je einen der beiden Bögen kalkulieren.

## Bedienauflage

[LCSC Front Panel](https://www.lcsc.com/front-panel/custom-quote) · [Blaues Druckpaket](components/panel/print/Bitmap_With_Cutline_CMYK.zip) · [Einzelne Schnittkontur](components/panel/print/Cutline_Only.ai) · [Muster auf der Konsole](components/panel/README.md)

1. Eine **lose, flache, randlos bedruckte Folie** anfragen. Bei der Konfiguration war **PET mit 0,125 mm** gewählt. Die Vorgabe war ohne Kleber und ohne zusätzliche Laminierung. Die endgültig gelieferte Folienstärke ist nicht separat bestätigt.
2. Im ZIP liegen das blaue CMYK-Motiv als PSD, die Schnittkontur als AI und eine kombinierte AI-Datei. Die Schnittkontur einschliesslich der drei Laschen misst rund **118 × 130 mm**. Die 150 × 150 mm grosse Zeichenfläche der kombinierten AI ist grösser. Bei der Produktion die separate Vektorkontur verwenden.
3. Die [blaue Auflage](references/photos/console-overlay-lit.jpg) als Referenz für die Lichtfelder beilegen. Die rote Linie der Kontrollansicht dient nur dem Schnitt. Die runden Symbole und die mittleren Balken sollen Licht durchlassen und bleiben als Folie erhalten.
4. Für die Bemusterung wurden die markierten Bereiche mit **70, 75, 80, 85 und 90 %** Transparenz angefragt. Jedes Muster beschriften lassen. Die Prozentwerte sind Einstellungen des Druckdienstleisters. Die tatsächliche Lichtdurchlässigkeit und die endgültige Auswahl sind nicht dokumentiert.
5. Die [Muster](references/photos/overlay-samples.jpg) auf derselben Konsole bei gleichem Umgebungslicht vergleichen. Unbeleuchtet müssen Symbole und Farben erkennbar bleiben. Beleuchtet sollten einzelne Balken und Spielerfarben klar voneinander zu unterscheiden sein. Für eine Serie den gewählten Musterwert und die Stückzahl identischer Auflagen getrennt angeben.

## SD-Etikett

[Vograce · Matte Stickers](https://vograce.com/collections/custom-stickers-format/products/custom-die-cut-matte-stickers) · [Sticker it · Bestellablauf](https://www.stickerit.co/support/how-to-order) · [Bild und Quelldateien](components/sd-label/README.md)

Das Endformat ist **20 × 25 mm mit 1,5 mm Eckenradius**. Mit 2 mm Beschnitt ringsum misst die PDF-Seite 24 × 29 mm. Die Schnittlinie liegt auf jeder Seite 2 mm vom Rand entfernt.

- **Vograce.** Die Freigabeansicht nennt `Custom Die Cut Matte Stickers`, mattes Vinyl, 10 Stück. Die angezeigte Kategorie 1,5 Zoll entspricht 38,1 mm. Vor der Freigabe das tatsächliche Schnittmass von 20 × 25 mm bestätigen lassen. Wegen einer unscharfen AI-Vorschau wurde zusätzlich die [PSD-Datei](components/sd-label/Yvio_FDK_Sd-Card_Sticker.psd) angefordert.
- **Sticker it.** Bestellt wurden zehn konturgeschnittene Etiketten. Beim Öffnen der Illustrator-Datei fehlte eine verknüpfte Grafik. Deshalb [Motiv](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Graphics.pdf), [Schnittkontur](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Cut.pdf) und [Kontrollansicht](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Graphics_Cut.pdf) gemeinsam übergeben. Alternativ beim Speichern der AI alle verknüpften Bilder einbetten. Das bestellte Material bei diesem Anbieter ist nicht belegt.

**Englischer Hinweis für die Druckfreigabe**

> Final cut size 20 × 25 mm, corner radius 1.5 mm. The artwork includes 2 mm bleed on each side. Print at 100% scale, edge to edge. Use the contour for cutting only. Please confirm the finished dimensions before production.
