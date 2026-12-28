# Wie die Yvio die Spielsteine erkennt

Stell ein Schiff in Cartagena auf den Steg. Direkt unter dem Spielstein liegt die grosse Spule A2. Zwei Leiterbahnen verbinden sie mit A1 unter dem linken unteren Teil der Konsole. Beide sitzen auf derselben Platine (BL). Der Abstand zwischen Brettmitte und Steg beträgt knapp 14 cm.

![Acht Häfen in Blau und vier Waren in Grün mit den zugehörigen Spulen unter der Yvio](coils/field-map.svg)

Die Linien zeigen, welche Spulen zusammengehören. Den genauen Verlauf der Leiterbahnen findest du im [PCB-Layout](pcbs/README.md). Auf der [Schablone](coils/README.md) hat Cartagena die Nummer **1**.

## Spulen im Kartonbrett

| Geöffnetes Yvio-Spielbrett | Detail am Konsolenfuss |
| :---: | :---: |
| [![Unter der abgelösten Grafik sind oben links kleine Spulen und weiter unten eine grosse Spule sichtbar](coils/board-scan.png)](coils/board-scan.pdf) | [![Freigelegte Spiralen im Karton neben der runden Aussparung und paarweise verlaufende Leiterbahnen](coils/coil-analysis.jpg)](coils/coil-analysis.png) |

Für den Scan wurde die bedruckte Schicht eines anderen Yvio-Spiels abgelöst. Oben links liegen mehrere kleine Spiralen neben der runden Aussparung für den Konsolenfuss. Folge den grünen Streifen nach unten bis zum Rand der abgelösten Schicht. Dort ist eine grosse Spirale zu sehen. In der Detailaufnahme lassen sich die beiden Leiterbahnen eines Paars einzeln verfolgen.

Die [Handskizze](../references/photos/coil-pair-sketch.jpg) zeigt für fünf grosse Spulen die Wickelrichtungen **rechts, links, rechts, rechts, links**. Die Richtung wechselt also nur teilweise. Im Nachbau sind alle 24 Spiralen rechtsdrehend. Die Yvio erkennt die Figuren auch ohne Wechsel der Wickelrichtung.

## Drei Spulen pro Feld

| Ort | Was dort sitzt | Vermutete Funktion |
| --- | --- | --- |
| Im Boden der Konsole | Eine von 20 Leiterplattenspulen, mit der Elektronik verbunden | Ein Feld anregen und eine Antwort aufnehmen |
| Im Brett unter der Konsole | Kleine Spirale, nominal 16 mm, sieben Windungen | Das Feld der darüberliegenden Konsolenspule aufnehmen |
| Im Brett unter dem Hafen oder Warensymbol | Grosse Spirale, nominal 35 mm, vier Windungen | Das Feld am Spielstein bereitstellen |

Die [beiden Brettspulen](coils/README.md#so-ist-ein-paar-verschaltet) bilden einen geschlossenen Stromkreis. Das Brett arbeitet passiv. Es braucht weder eine Stromversorgung noch Steckkontakte zur Konsole. Kein Leiterzug überquert eine Fuge.

**So lässt sich die Erkennung erklären.** Die Konsole wählt eine ihrer Spulen aus. Ihr Wechselfeld induziert in der kleinen Brettspule eine Spannung. Durch den gemeinsamen Stromkreis entsteht auch an der grossen Spule am Steg ein Wechselfeld. Ändert der Transponder im Spielstein seine Last, kann die Konsole diese Änderung über das Spulenpaar erfassen. Die gewählte Spule liefert in diesem Modell den Ort, die Antwort des Steins seine Identität.

Die genaue Schaltfolge, der Transpondertyp und das Datenformat sind unbekannt. Auch die Zuordnung der Spielerfarben und die interne Nummerierung der Firmware lassen sich aus dem Layout allein nicht bestimmen.

## Elektronik der Konsole

| Spulenseite | Bestückungsseite | Anzeige |
| :---: | :---: | :---: |
| [![Zwanzig Leiterplattenspulen im Gehäuseboden](../references/photos/console-coil-board.jpg)](../references/scans/console-pcb.pdf) | [![Elektronik der Spulenplatine mit zwei Flachbandleitungen](../references/photos/console-pcb-ribbon.jpg)](../references/photos/console-pcb-ribbon.jpg) | [![LED-Reihen und äussere Gruppen auf der Anzeigeplatine](../references/photos/console-led-matrix.jpg)](../components/panel/README.md) |

Im Boden sitzen vier Gruppen mit je fünf Spulen. Auf der Rückseite sind zwei Flachbandleitungen an X1 und X2 angeschlossen. Beim Umdrehen der Platine kehrt sich die Blickrichtung um. Richte die [Schablone](../references/photos/console-coil-template.jpg) an den Aussparungen für die Füsse aus, um die Seiten zu vergleichen.

| IC7 und Q1 zwischen den Steckern und der Spulenelektronik | IC5 und zwei benachbarte Schaltungsgruppen |
| :---: | :---: |
| [![IC7 mit Quarz Q1 und Steckern X1 und X2](../references/photos/console-pcb-controller.jpg)](../references/photos/console-pcb-controller.jpg) | [![IC5 neben D45 bis D50 und RET57 bis RET64](../references/photos/console-pcb-detail.jpg)](../references/photos/console-pcb-detail.jpg) |

### IC7 und Q1

Auf IC7 ist `MLX90121` zu lesen, auf dem benachbarten Quarz Q1 steht `13.56`. Das [Melexis-Datenblatt, S. 1 und 5](https://media.digikey.com/pdf/Data%20Sheets/Melexis%20PDFs/MLX90121.pdf) beschreibt einen RFID-Transceiver für 13,56 MHz. Das spricht für diese Frequenz. Eine Messung am Brett liegt nicht vor.

### IC5 und die Spulenauswahl

IC5 trägt die Aufschrift `LVC595A`. Der [74LVC595A](https://assets.nexperia.com/documents/data-sheet/74LVC595A.pdf) ist ein 8-Bit-Schieberegister mit Ausgangsspeicher. Daneben wiederholen sich die Gruppen D45–D47 mit RET57–RET60 sowie D48–D50 mit RET61–RET64. Eine serielle Ansteuerung der Spulen ist damit plausibel. Welcher Ausgang welche Gruppe schaltet, bleibt offen.

### Anzeige

Die [LEDs](../components/panel/README.md) beleuchten die Balken und Spielerfarben in der Mitte sowie die Symbole am Rand. Zur Orientierung dient das [Lautsprechergitter](../references/scans/console-speaker.jpg). Die Symbole auf der Folie haben eine andere Anordnung als die 20 Spulen im Boden.

## Zuordnung der Häfen und Waren

1. Die [Zeichnung](coils/gameboard-coil-reference.pdf) zeigt pro Viertel drei Spulen weiter aussen und zwei weiter innen. Übernimm diese Positionen einzeln, wenn du das Layout neu zeichnest.
2. Vier gleiche [Testplatinen](pcbs/prototype/README.md), jeweils um 90° gedreht, machen alle 20 Positionen zugänglich. Die Zettel im Foto markieren die ermittelten Häfen und Waren.
3. Auf dem fertigen Brett bleiben zwölf Paare übrig. UL enthält fünf, UR zwei, BL drei und BR zwei. Die [Tabelle](coils/README.md#spulenpaare-im-nachbau) verbindet jede Position mit den Bauteilnummern im Layout.

![Gegenüberstellung der Kartenzuordnung und des Testaufbaus mit beschrifteten Feldern](coils/board-prototype-comparison.jpg)

## Spielstein und Schiff

Der [Spielstein](mechanics/Yvio-Spielstein-Seitenprofil.pdf) ist 10 mm hoch und hat maximal 35,5 mm Durchmesser. Die grosse Brettspule misst nominal 35 mm. Der Gehäusedurchmesser sagt nichts über die Grösse der Antenne im Stein aus.

[<img src="../references/photos/karavelle-base-bottom.jpg" width="260" alt="Gelber Yvio-Spielstein in der Unterseite der Karavelle">](../components/ships/README.md#spielsteine-einsetzen)

Der [farbige Rand](../references/photos/fleet-front.jpg) am Schiff zeigt, welcher Stein in den Sockel gehört. Für die Erkennung braucht jedes [Schiff](../components/ships/README.md) einen eigenen Stein.

## Ergebnis im Spielbetrieb

Die Yvio erkennt die Schiffe auf dem fertigen Brett. Das Spiel läuft wie das Original, auch mit den [selbst kopierten SD-Karten](../software/README.md).

## Eigene Nachbauten prüfen

Teste nur in einem Spielzug, in dem die Konsole die jeweilige Aktion erwartet. Ändere pro Versuch entweder den Spielstein oder das Feld. So kannst du feststellen, ob der Fehler mit der Figur wandert.

| Beobachtung | Nächster Test |
| --- | --- |
| Ein Schiff reagiert auf mehreren Feldern nicht | Prüfe den Sitz des Steins im Sockel. Teste denselben Stein einzeln und einen zweiten Stein am selben Feld. |
| Mehrere Steine reagieren nur an einem Hafen nicht | Zentriere den Stein auf dem Steg. Vergleiche die Position mit der [Karte](coils/field-map.svg) und prüfe das zugehörige Spulenpaar im Layout. |
| Mehrere Felder eines Viertels fallen aus | Prüfe, ob das Viertel flach aufliegt und der Konsolenfuss in der Aussparung sitzt. |
| Die Erkennung funktioniert nur bei leichtem Versatz | Wiederhole den Test mit demselben Stein. Notiere Abstand zur Brettoberfläche und Versatz vom Sollpunkt. |

Für Cartagena liegt der Sollpunkt 63 mm links und 124 mm unter der Brettmitte. Die Netze auf BL heissen `COIL_1_P` und `COIL_1_N`. Halte für einen Vergleich Konsolenvariante, Spielversion, Layoutstand, Spielphase, Position, Figur und erfolgreiche Versuche pro Durchgang fest.
