# Teile bestellen

Für ein Spiel brauchst du vier verschiedene Platinen, vier Schiffe, zwei Kartonbögen und eine blaue Folie. Die Konsole, vier Yvio-Spielsteine und die [SD-Karte](software/README.md) kommen separat dazu.

| Teil | Anbieter | Material und Ausführung | Bedarf pro Spiel |
| --- | --- | --- | --- |
| [Spielbrett](#spielbrett) | JLCPCB | FR-4, 1,6 mm, 2 Lagen, weisse Lötstoppmaske, ENIG, Mehrfarbdruck | 1 × UL, UR, BL und BR |
| [Schiffe](#schiffe) | JLC3DP | WJP, Full Color Tough Resin, ohne Oberflächenbehandlung | 1 × jedes Modell |
| [Tableaus und Plättchen](#tableaus-und-plättchen) | MB Print | 2 mm Buchbinderkarton, beidseitig bedruckt, matt | je 1 Bogen pro Schnittmuster |
| [Bedienauflage](#bedienauflage) | LCSC | PET, 0,125 mm angefragt | 1 × blaues Motiv |
| [SD-Etikett](#sd-etikett) | Vograce oder Sticker it | Mattes Vinyl bei Vograce | 1 × pro Karte |

Die Stückzahlen oben gelten für **ein Spiel**. In der [Kostenübersicht](kosten.md) stehen die tatsächlich bestellten Mengen. Lade ZIPs auf GitHub über **Download raw file** herunter. Falls das Paket für die Folie nur wenige Bytes gross ist, lade es mit [Git LFS](README.md#dateien-herunterladen) nach.

## Spielbrett

### 1. Vier Platinen bei JLCPCB anlegen

Öffne den [PCB-Konfigurator](https://jlcpcb.com/quote) und lade pro Position **ein komplettes ZIP** hoch. Die Dateien darin haben bei allen vier Platinen dieselben Namen. Beim Entpacken in einen gemeinsamen Ordner würden sie einander überschreiben.

| ZIP | Lage von oben | Aussenmass mit Verbindungsnasen, ca. | Prüfpunkte auf der Karte |
| --- | --- | --- | --- |
| [UL](board/pcbs/ul/Gerber_Color_Yvio_FDK_PCB_UL.zip) | oben links | 285,05 × 280 mm | Getreide, Holz, Tabak, Camarco, Spring Point |
| [UR](board/pcbs/ur/Gerber_Color_Yvio_FDK_PCB_UR.zip) | oben rechts | 280 × 285,05 mm | Puerto Plata, San Juan |
| [BL](board/pcbs/bl/Gerber_Color_Yvio_FDK_PCB_BL.zip) | unten links | 280 × 285,05 mm | Rum, Prinzapolca, Cartagena |
| [BR](board/pcbs/br/Gerber_Color_Yvio_FDK_PCB_BR.zip) | unten rechts | 285,05 × 280 mm | Kingstown, Curaçao |

Jedes Viertel deckt 280 × 280 mm ab. Die Verbindungsnasen ragen 5,05 mm über den Rand hinaus. Behalte beim Upload das Mass von rund 285 mm für die längere Seite bei. Die Nasen verschwinden beim [Zusammenstecken](references/photos/board-assembled.jpg) in der Nachbarplatine.

### 2. Fertigungsoptionen einstellen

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

Die Einstellungen stammen aus der Bestellung für BL. Kontrolliere sie für alle vier Positionen im Warenkorb. Bei fünf Stück je Position erhältst du fünf komplette Bretter.

### 3. Vorschau kontrollieren

- **Umriss** – In `Gerber_BoardOutlineLayer.GKO` müssen die Nasen, die Aussparungen und ein rundes Loch für den Konsolenfuss zu sehen sein.
- **Farbdruck** – Die Karte steckt in `Fabrication_ColorfulTopSilkscreen.FCTS`. Zeigt die Vorschau nur Leiterbahnen und einfarbigen Druck, lass dir vor der Freigabe die [Farbansicht](https://jlcpcb.com/help/article/how-to-design-multi-color-silkscreen-using-easyeda) bestätigen.
- **Ausrichtung** – Vergleiche die vier Motive mit der [Spulenkarte](board/coils/field-map.svg). Alle vier Teile des Strudels müssen an den inneren Ecken liegen.
- **Gold** – In `Gerber_TopSolderMaskLayer.GTS` haben UL und UR je drei Öffnungen, BL und BR je zwei. Prüfe an den [zehn Stellen](board/enig-v6/README.md), ob das Kupfer frei liegt und der Farbdruck es ausspart.

Teste vor einer grösseren Serie die Passung der vier Teile und die [Erkennung der zwölf Felder](board/hardware.md#eigene-nachbauten-prüfen).

## Schiffe

1. Lade die vier ZIPs einzeln als [Farbmodelle](https://jlc3dp.com/help/article/instructions-for-placing-full-color-printing-orders) hoch. Jedes ZIP enthält OBJ, MTL und PNG.
2. Wähle bei [JLC3DP](https://jlc3dp.com/3d-printing/white-jet-process) **WJP (Resin) → Full Color Tough Resin → Multicolor → No surface finish**. Bestell für einen Satz jedes Modell einmal.
3. Stell die Einheit auf **mm** und prüfe das Segelmotiv, die Wimpel und den farbigen Sockelrand in der [Vorschau](components/ships/README.md). Bei einem grauen Modell fehlt meist die Textur.

| Druckpaket | Segelmotiv | Länge × Höhe × Breite in mm |
| --- | --- | --- |
| [Brigantine](components/ships/print/brigantine-full-color.zip) | Grüner Delfin | 67,03 × 57,98 × 41,62 |
| [Karavelle](components/ships/print/karavelle-full-color.zip) | Gelber Stern | 56,44 × 53,92 × 41,62 |
| [Kogge](components/ships/print/kogge-full-color.zip) | Roter Drache | 54,91 × 58,90 × 41,62 |
| [Galeone](components/ships/print/galeone-full-color.zip) | Blaue Muschel | 67,69 × 65,90 × 41,62 |

Die Tabelle folgt den OBJ-Achsen. JLC zeigte für die Brigantine 58 × 55,3 × 47,8 mm an. Der Grund für die Abweichung ist unklar. Prüfe zuerst die Ausrichtung und die [Passung des Spielsteins](board/mechanics/Yvio-Spielstein-Seitenprofil.pdf), bevor du das Modell skalierst. Die Vertiefung im Sockel muss offen bleiben.

### Dünne Teile und Stützen

JLC empfahl bei diesem Auftrag mindestens 1 mm Wandstärke, möglichst 2 mm und bei schlanken Teilen mindestens 2 mm. Die beanstandeten Stellen wurden auf etwa 1 mm verstärkt. Einzelne Stellen um 0,8 mm blieben auf eigenes Risiko im Druck. Lass Segelkanten, Wimpel und Masten für jedes Schiff nach den [WJP-Vorgaben](https://jlc3dp.com/help/article/wjp-products-design-guidelines) prüfen.

Die Bestellung umfasste zwei Exemplare je Modell. Für alle vier Typen berechnete JLC [spezielle Stützen](kosten.md#schiffe). Das zunächst angefragte PAC-HP Nylon war damals nicht lieferbar.

## Tableaus und Plättchen

Leg bei [MB Print](https://mbprint.pl/en/product/tokens/) zwei Artikel mit **2 mm Buchbinderkarton, beidseitigem Druck und Finish Matt** an. Pro Zeile brauchst du je eine Datei aus den Spalten **Druckmotiv** und **Schnittlinie**. Seite 1 und 2 gehören zur Vorder- und Rückseite desselben Bogens.

| Artikel | Druckmotiv | Schnittlinie | Kontrollansicht | Inhalt eines Bogens |
| --- | --- | --- | --- | --- |
| Tableaus | [Graphics](components/cardboard/mb-print/Yvio_FDK_Tableaus_Graphics.pdf) | [Cut](components/cardboard/mb-print/Yvio_FDK_Tableaus_Cut.pdf) | [PDF](components/cardboard/mb-print/Yvio_FDK_Tableaus.pdf) | 4 Tableaus à 130 × 200 mm, Rückseite blau |
| Plättchen | [Graphics](components/cardboard/mb-print/Yvio_FDK_Tokens_Graphics.pdf) | [Cut](components/cardboard/mb-print/Yvio_FDK_Tokens_Cut.pdf) | [PDF](components/cardboard/mb-print/Yvio_FDK_Tokens.pdf) | 263 Teile einschliesslich Münzen |

Für ein Spiel reicht je ein Bogen. Bei der [Bestellung für den Nachbau](kosten.md#kartonbögen-von-mb-print) wurde der Bogen mit Münzen und Plättchen zweimal gedruckt, der Bogen mit den vier Tableaus einmal.

1. Lass das Seitenformat der [MB-Print-Vorlage](components/cardboard/mb-print/szablon_zetony.pdf) unverändert. Die PDFs messen mit Rand etwa 336,35 × 493,35 mm, der innere Rahmen 310 × 467 mm. Bei Anpassung an A3 werden die Teile zu klein.
2. Leg Druckmotiv und Schnitt mit identischem Seitenursprung übereinander. Die [kombinierten PDFs](components/cardboard/mb-print/README.md) zeigen die Sollposition. Die Konturlinien dienen nur zum Schneiden.
3. Für die Kontrolle der Rückseite spiegelst du eine **Kopie** der zweiten Schnittseite horizontal und legst sie auf die erste. Die Konturen müssen sich decken. Schick die gelieferten PDFs unverändert an die Druckerei.
4. Übermittle pro Artikel beide Dateien zusammen. Beim damaligen Auftrag bekam MB Print je einen Transferlink. Während der Dateiprüfung stand der Auftrag auf `On hold`. Die Zahlungsaufforderung kam anschliessend.

Der Plättchenbogen enthält 186 Kreise (Ø 18 mm), 18 Ovale (12 × 18 mm), 23 Quadrate (15 × 15 mm) und je 18 Rechtecke in 12 × 17 mm und 20 × 15 mm. Das ergibt 263 Teile.

## Bedienauflage

Fordere bei [LCSC Front Panel](https://www.lcsc.com/front-panel/custom-quote) eine **lose, flache PET-Folie mit randlosem Druck** an. Im Konfigurator waren 0,125 mm gewählt, ohne Kleber und ohne zusätzliche Laminierung. Die endgültige Materialstärke ist nicht bestätigt.

1. Lade das [blaue Druckpaket](components/panel/print/Bitmap_With_Cutline_CMYK.zip) hoch. Es enthält das CMYK-Motiv als PSD, die [Schnittkontur](components/panel/print/Cutline_Only.ai) und eine kombinierte AI zur Kontrolle.
2. Gib als Zuschnitt die Aussenkontur mit allen drei Laschen an, etwa **118 × 130 mm**. Die Zeichenfläche der AI misst 150 × 150 mm. Die rote Linie darf im Druck nicht sichtbar sein.
3. Leg das [Foto der beleuchteten Folie](references/photos/console-overlay-lit.jpg) bei. Die runden Symbole und die Balken müssen Licht durchlassen. Diese Flächen bleiben geschlossen.
4. Lass dir Muster mit beschrifteten Transparenzwerten schicken. Angefragt waren **70, 75, 80, 85 und 90 %** für die markierten Bereiche. Das sind Druckeinstellungen. Für die Lichtdurchlässigkeit gibt es keine Messwerte.
5. Vergleiche die [Muster](references/photos/overlay-samples.jpg) auf derselben [Konsole](components/panel/README.md) bei gleichem Licht. Prüfe zuerst die Symbole bei ausgeschalteten LEDs und dann die einzelnen Balken und Spielerfarben im Betrieb. Gib für die Serie den Wert deines Musters an. Die ursprüngliche Auswahl ist nicht dokumentiert.

## SD-Etikett

Das [Etikett](components/sd-label/README.md) ist optional. Bestell **20 × 25 mm mit 1,5 mm Eckenradius**. Die PDF-Seite misst 24 × 29 mm, weil das Motiv rundum 2 mm Beschnitt hat.

- [Vograce](https://vograce.com/collections/custom-stickers-format/products/custom-die-cut-matte-stickers) – Im Korrekturabzug standen zehn `Custom Die Cut Matte Stickers` aus mattem Vinyl. Die Kategorie 1,5 Zoll entspricht 38,1 mm. Lass dir das tatsächliche Schnittmass bestätigen. Bei unscharfer AI-Vorschau kannst du die [PSD](components/sd-label/Yvio_FDK_Sd-Card_Sticker.psd) nachreichen.
- [Sticker it](https://www.stickerit.co/support/how-to-order) – Schick [Motiv](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Graphics.pdf), [Schnittkontur](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Cut.pdf) und [Kontrollansicht](components/sd-label/Yvio_FDK_Sd-Card_Sticker_Graphics_Cut.pdf) zusammen. Bei der AI fehlte der Druckerei eine verknüpfte Grafik. Falls du die AI verwendest, bette die Bilder ein. Bestellt waren zehn konturgeschnittene Etiketten. Das Material ist unbekannt.

### Text für die Druckfreigabe

> Final cut size 20 × 25 mm, corner radius 1.5 mm. The artwork includes 2 mm bleed on each side. Print at 100% scale, edge to edge. Use the contour for cutting only. Please confirm the finished dimensions before production.
