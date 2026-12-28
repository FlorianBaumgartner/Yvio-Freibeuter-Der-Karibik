# Wie die Yvio ein Schiff auf dem Spielbrett erkennt

Ein Schiff steht in Cartagena, rund 14 cm von der Brettmitte entfernt. Die Elektronik sitzt in der Mitte. Wie erreicht sie den Hafen? Unter dem Steg liegt eine grosse Spule. Zwei Leiterbahnen verbinden sie mit einer kleinen Spule unter der Konsole. Wer diesen Weg auf der Karte verfolgt, landet bei **Position 1**.

![Lage der zwölf Spulenpaare, Häfen in Blau und Waren in Grün](coils/field-map.svg)

Die Kreise zeigen die Lage und die Nenndurchmesser der **Brettspulen**. Die Linien verbinden jeweils ein Paar und vereinfachen den Leiterbahnverlauf. Die graue Fläche markiert den Bereich unter der Konsole. [Koordinaten, Bauteilnummern und Netzbelegung](coils/README.md)

## Drei Spulen an einem Spielort

| Ort | Was dort sitzt | Aufgabe im Modell der Erkennung |
| --- | --- | --- |
| Im Boden der Konsole | Eine von 20 Leiterplattenspulen, mit der Elektronik verbunden | Ein Feld anregen und eine Antwort aufnehmen |
| Im Brett unter der Konsole | Kleine Spirale, nominal 16 mm, sieben Windungen | Das Feld der darüberliegenden Konsolenspule aufnehmen |
| Im Brett unter dem Hafen oder Warensymbol | Grosse Spirale, nominal 35 mm, vier Windungen | Das Feld am Spielstein bereitstellen |

**Am Layout belegt** sind die beiden Spiralen im Brett und ihre Verbindung. Das Brett arbeitet passiv. Die vier Platinen haben in den Fertigungsdaten weder eine Stromversorgung noch einen Stecker zur Konsole. Beide Spiralen eines Paars liegen auf derselben Platine. Über die Fugen müssen keine Signale geführt werden.

**Plausibles Funktionsmodell** – Die Elektronik wählt eine Konsolenspule aus. Deren magnetisches Wechselfeld induziert eine Spannung in der kleinen Brettspule. Der Strom im geschlossenen Spulenpaar erzeugt am Hafen wiederum ein Wechselfeld. Ändert ein Transponder im Spielstein seine elektrische Last, kann diese Änderung über dasselbe Paar zur Konsole zurückwirken. Die ausgewählte Spule würde damit den Ort liefern, die Antwort des Spielsteins seine Identität. Das erklärt, wie verschiedene Schiffe nacheinander am selben Steg erkannt werden könnten.

**Offen** bleiben die tatsächliche Schaltfolge, die Art des Transponders, die übertragenen Daten und die Zuordnung zu Spielerfarben. Die Nummern auf der Karte folgen der Projektschablone. Ob die Firmware intern dieselben Nummern verwendet, ist unbekannt.

## Was in der Konsole steckt

| Spulenseite | Bestückungsseite | Anzeige |
| :---: | :---: | :---: |
| [![Zwanzig Leiterplattenspulen im Gehäuseboden](../references/photos/console-coil-board.jpg)](../references/scans/console-pcb.pdf) | [![Elektronik der Spulenplatine mit zwei Flachbandleitungen](../references/photos/console-pcb-ribbon.jpg)](../references/photos/console-pcb-ribbon.jpg) | [![LED-Reihen und äussere Gruppen auf der Anzeigeplatine](../references/photos/console-led-matrix.jpg)](../components/panel/README.md) |

Die Spulen sitzen in vier Gruppen zu je fünf Positionen. Auf der Rückseite wiederholen sich rund um die Mitte ähnliche Bauteilgruppen. Zwei Flachbandleitungen sind an **X1** und **X2** angeschlossen. Beim Vergleich der beiden Platinenseiten kehrt sich die Blickrichtung um. Zur Orientierung dienen die Aussparungen im Gehäuse und die [nummerierte Schablone](../references/photos/console-coil-template.jpg).

| IC7 und Q1 zwischen den Steckern und der Spulenelektronik | IC5 und zwei benachbarte Schaltungsgruppen |
| :---: | :---: |
| [![IC7 mit Quarz Q1 und Steckern X1 und X2](../references/photos/console-pcb-controller.jpg)](../references/photos/console-pcb-controller.jpg) | [![IC5 neben D45 bis D50 und RET57 bis RET64](../references/photos/console-pcb-detail.jpg)](../references/photos/console-pcb-detail.jpg) |

- **Funkteil.** Die Beschriftung von IC7 lässt sich als `MLX90121` lesen. Daneben trägt Q1 die Markierung `13.56`. Das [Melexis-Datenblatt zum MLX90121, S. 1 und 5](https://media.digikey.com/pdf/Data%20Sheets/Melexis%20PDFs/MLX90121.pdf) beschreibt einen RFID-Sendeempfänger für 13,56 MHz. Die Übereinstimmung spricht für diese Betriebsfrequenz. Eine Frequenzmessung am Brett steht aus.
- **Auswahl der Spulen.** IC5 trägt die Kennzeichnung `LVC595A`. Laut [Nexperia-Datenblatt](https://assets.nexperia.com/documents/data-sheet/74LVC595A.pdf) ist der 74LVC595A ein 8-Bit-Schieberegister mit Ausgangsspeicher. Im Foto liegen die Gruppen D45–D47 mit RET57–RET60 und D48–D50 mit RET61–RET64 nebeneinander. Das passt zu einer seriell gesteuerten Spulenauswahl. Welcher Ausgang welche Gruppe schaltet, lässt sich aus dem Foto allein nicht ableiten.
- **Anzeige und Gehäuse.** Die [Anzeigeplatine](../components/panel/README.md) trägt LED-Reihen in der Mitte und weitere LEDs am Rand. Die blaue Freibeuter-Auflage ordnet ihnen Balken, Spielerfarben und Aktionssymbole zu. Die Laschen legen die Orientierung fest. Die [Gehäuseansicht](../references/scans/console-speaker.jpg) zeigt das Lautsprechergitter neben der runden Bedienfläche. Die sichtbaren Symbole auf der Oberseite sind eine eigene Anordnung und liefern keine Nummerierung für die Spulen am Boden.

## Spulen im Kartonbrett

| Geöffnetes Yvio-Spielbrett | Detail am Konsolenfuss |
| :---: | :---: |
| [![Unter der abgelösten Grafik sind oben links kleine Spulen und weiter unten eine grosse Spule sichtbar](coils/board-scan.png)](coils/board-scan.pdf) | [![Freigelegte Spiralen im Karton neben der runden Aussparung und paarweise verlaufende Leiterbahnen](coils/coil-analysis.jpg)](coils/coil-analysis.png) |

Das untersuchte Kartonbrett stammt aus einem anderen Yvio-Spiel. Oben links im Scan liegen die kleinen Spulen dicht um die Aussparung für den Konsolenfuss. Weiter unten ist am Rand der abgelösten Grafik eine grosse Feldspule zu erkennen. Die grünen Streifen machen die Wege der Leiterbahnpaare sichtbar.

**Wickelrichtung.** In der [Handskizze](../references/photos/coil-pair-sketch.jpg) wechseln sich rechts- und linksdrehende Spiralen stellenweise ab. Die fünf grossen Spulen sind der Reihe nach mit **R, L, R, R, L** markiert. Die beiden aufeinanderfolgenden R zeigen, dass das Muster Ausnahmen hat. Für die Erkennung scheint die Wickelrichtung im untersuchten Aufbau keine entscheidende Rolle zu spielen. Ein direkter Vergleich mit umgekehrter Wicklung am selben Feld steht noch aus.

## Vom freigelegten Brett zum Nachbau

1. **Spulenpaare nachzeichnen.** Jeweils beide Leiterbahnen von der kleinen zur grossen Spule verfolgen. Im [Platinenlayout des Nachbaus](coils/README.md#so-ist-ein-paar-verschaltet) haben alle zwölf Paare dieselbe Anschlussbelegung und alle Spiralen dieselbe Wickelrichtung (`Right`).
2. **Die Mitte ausrichten.** Die [Zeichnung mit den Positionen 1–20](coils/gameboard-coil-reference.pdf) teilt den Spulenkranz entlang der Brettfugen. Pro Viertel liegen drei Spulen weiter aussen und zwei weiter innen. Eine gleichmässige Verteilung auf einem einzigen Kreis würde diese Geometrie verfehlen.
3. **Alle Positionen zugänglich machen.** Vier um jeweils 90° versetzte [Testplatinen](pcbs/prototype/README.md) bilden zusammen 20 Spulenpaare. Die grossen Kreise sind gut zugänglich. Die Beschriftungen auf den Testplatinen dokumentieren, welcher Ort welcher Nummer zugeordnet wurde. Der Aufbau diente gleichzeitig als Druckprobe für Farben, Schrift und Passung.
4. **Die Karte bestücken.** Für Freibeuter sind acht Häfen und vier Waren dokumentiert. Die vier [endgültigen Layouts](pcbs/README.md) führen nur diese zwölf Paare bis zu ihren Positionen auf der Karte. So kommen oben links fünf, oben rechts zwei, unten links drei und unten rechts zwei Paare zusammen.

![Gegenüberstellung der Kartenzuordnung und des Testaufbaus mit beschrifteten Feldern](coils/board-prototype-comparison.jpg)

## Spielstein und Schiff

Die [Profilzeichnung](mechanics/Yvio-Spielstein-Seitenprofil.pdf) zeigt einen 10,0 mm hohen Spielstein mit maximal 35,5 mm Durchmesser. Das entspricht ungefähr dem Nenndurchmesser der grossen Brettspule. Die Masse beschreiben das Gehäuse des Steins. Die Grösse einer innenliegenden Antenne lässt sich daraus nicht bestimmen.

[![Die vier gedruckten Schiffe mit farbigen Sockelrändern](../references/photos/fleet-front.jpg)](../components/ships/README.md)

Die [Schiffsmodelle](../components/ships/README.md) unterscheiden sich an Segelmotiv, Rumpf und Sockelfarbe. Die Druckpakete liefern Geometrie und Farbe. Für die Erkennung ist zusätzlich zu klären, welcher Spielstein oder Transponder im jeweiligen Sockel sitzt und wie gross sein Abstand zum Brett ist.

## Was sich bereits prüfen lässt

**Cartagena als Referenz.** Die Mitte der grossen Spule liegt vom Kartenkreuz aus 63 mm links und 124 mm unten. Das ist die Position des Stegs. Der Schriftzug liegt weiter unten. Auf der Platine BL führt der Weg von der grossen Spule A2 zurück zu A1 unter der Konsole. Die zugehörigen Netze heissen `COIL_1_P` und `COIL_1_N`.

Für einen Funktionstest zuerst in einer passenden Spielphase denselben bekannten Spielstein am Referenzfeld und am Nachbau vergleichen. Danach am selben Feld die Figur wechseln und anschliessend mit derselben Figur ein zweites Feld prüfen. So lassen sich Fehler, die einem bestimmten Stein folgen, von Fehlern an einem bestimmten Feld unterscheiden. Bei einer ausbleibenden Antwort auch die Orientierung der Konsole und den Abstand des Steins zur Oberfläche festhalten.

Pro Versuch gehören Konsolenvariante, Spielversion, Platinenstand, Spielphase, Position, Figur, erwartete und tatsächliche Reaktion sowie die Anzahl erfolgreicher Wiederholungen ins Protokoll. Die Fotos belegen die mechanische Montage. Eine vollständige Messreihe über alle zwölf Felder und vier Schiffe fehlt noch.

**Voraussetzung für den Spieltest** ist eine startfähige Spielkarte. Die [manuell vorbereitete FAT16-Karte](../software/README.md) wurde von der Konsole nicht erkannt. Dieser Versuch liefert daher keine Aussage über die Funktion der Spulen.
