# Yvio – Freibeuter der Karibik nachbauen

Für «Freibeuter der Karibik» kannst du das Spielbrett direkt als vier farbig bedruckte Platinen bestellen. Die Kupferbahnen bilden die Spulen für die acht Häfen und vier Warenfelder. Du steckst die vier Teile zusammen und setzt die Yvio in die Mitte. Löten ist nicht nötig.

Du brauchst eine **Yvio-Konsole**, die **vier farbigen Yvio-Spielsteine** und eine **SD-Karte mit dem Spiel**. Die Spielsteine passen von unten in die Sockel der gedruckten Schiffe.

<a href="board/README.md"><img src="references/photos/board-assembled.jpg" width="35%" alt="Fertiges Spielbrett mit der Yvio in der Mitte"></a>
<a href="components/ships/README.md"><img src="references/photos/fleet-front.jpg" width="62%" alt="Die vier gedruckten Schiffe mit farbigen Sockeln"></a>

## Teile für ein Spiel

Wenn dir nur das Brett fehlt, genügen die vier Gerber-ZIPs aus der ersten Zeile. Lade jedes ZIP als eigenen Auftrag hoch. Die [Bestellanleitung](bestellanleitung.md) enthält die Einstellungen für Material, Farbe und Zuschnitt.

| Teil | Stückzahl | Dateien | Fertigung |
| --- | --- | --- | --- |
| Spielbrett, 56 × 56 cm | 1 je Viertel | [UL](board/pcbs/ul/Gerber_Color_Yvio_FDK_PCB_UL.zip) · [UR](board/pcbs/ur/Gerber_Color_Yvio_FDK_PCB_UR.zip) · [BL](board/pcbs/bl/Gerber_Color_Yvio_FDK_PCB_BL.zip) · [BR](board/pcbs/br/Gerber_Color_Yvio_FDK_PCB_BR.zip) | [JLCPCB, FR-4 mit Farbdruck](bestellanleitung.md#spielbrett) |
| Schiffe | 1 je Farbe | [Grün](components/ships/print/brigantine-full-color.zip) · [Gelb](components/ships/print/karavelle-full-color.zip) · [Rot](components/ships/print/kogge-full-color.zip) · [Blau](components/ships/print/galeone-full-color.zip) | [JLC3DP, Vollfarbdruck](bestellanleitung.md#schiffe) |
| Tableaus und Plättchen | 1 Bogen je Motiv | [Druck- und Schnittdateien](components/cardboard/mb-print/README.md) | [MB Print, 2 mm Karton](bestellanleitung.md#tableaus-und-plättchen) |
| Auflage für die Konsole | 1 | [Blaue Folie mit Schnittkontur](components/panel/print/Bitmap_With_Cutline_CMYK.zip) | [LCSC, PET](bestellanleitung.md#bedienauflage) |
| Etikett für die SD-Karte, optional | 1 | [Motiv und Schnitt](components/sd-label/README.md) | [Vograce oder Sticker it](bestellanleitung.md#sd-etikett) |

Bei einer Bestellung von fünf Brettern und acht Schiffen kosteten ein Brett und vier Schiffe anteilig **136,82 USD** inklusive Versand. Für die Einfuhr in die Schweiz kamen rund **25,69 CHF** dazu. Die [Kostenübersicht](kosten.md) enthält alle Bestellungen.

## Zusammenbauen und testen

1. [Leg die vier Platinen zusammen](board/README.md). Die Waren liegen links, die Kompassrose oben rechts. Die Nasen greifen wie Puzzleteile in die Aussparungen der Nachbarplatine.
2. Setz die Konsole mit ihren vier Füssen in die Löcher am Strudel. Leg die [blaue Folie](components/panel/README.md) so ein, dass die breite Lasche bei **OK** unten sitzt.
3. [Setz die Spielsteine ein](components/ships/README.md#spielsteine-einsetzen). Die Farbe am unteren Rand des Sockels gibt an, welcher Stein ins Schiff gehört. Verteile die [Tableaus und Plättchen](components/cardboard/README.md).
4. Starte das Spiel mit der SD-Karte. Wenn du einen Hafen anläufst, stell den Sockel **mittig auf den Steg**. Die [Spulenkarte](board/coils/field-map.svg) zeigt die genaue Position für alle acht Häfen und vier Waren.

Der Nachbau läuft auf der Yvio wie das Original, auch mit selbst kopierten SD-Karten. Die [Anleitung für macOS](software/docs/create-freibeuter-sd.md) beschreibt, wie du eine Karte aus den Spieldateien erstellst. **Das Skript löscht nach Bestätigung die gesamte gewählte Karte.**

## Technik und Quelldateien

Unter jedem Steg liegt eine 35-mm-Spule. Zwei Leiterbahnen verbinden sie mit einer kleineren Spule direkt unter der Konsole. Auf den [Fotos eines geöffneten Yvio-Kartonbretts](board/hardware.md#spulen-im-kartonbrett) kannst du die Leiterbahnen zwischen den Spulen verfolgen.

- [Felder testen und Fehler eingrenzen](board/hardware.md#eigene-nachbauten-prüfen)
- [Spulenpositionen und Anschlussbelegung](board/coils/README.md) sowie [Testplatine für alle 20 Positionen](board/pcbs/prototype/README.md)
- [Altium- und EasyEDA-Projekte](board/pcbs/README.md), [Kartengrafik](board/artwork/README.md) und [Fotos und Scans](references/README.md)
- [Druckvorlagen für das Spielmaterial](components/README.md) und [Aufbau der SD-Karte](software/README.md)

## Dateien herunterladen

Einzelne ZIPs und PDFs kannst du auf GitHub über **Download raw file** laden. Für eine lokale Kopie mit den Druckdaten reicht folgender Download mit Git LFS.

```sh
git lfs install
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/FlorianBaumgartner/Yvio-Freibeuter-Der-Karibik.git
cd Yvio-Freibeuter-Der-Karibik
git lfs pull --include="components/panel/print/Bitmap_With_Cutline_CMYK.zip"
```

Der Klon enthält bereits die Gerber-ZIPs, Schiffsmodelle und Druck-PDFs. Der letzte Befehl lädt die Folie nach. Für alle Arbeitsdateien (rund 4,2 GiB) verwende `git lfs pull`. Steht am Dateianfang `version https://git-lfs.github.com/spec/v1`, fehlt noch die eigentliche Datei.

## Lizenz

Die [MIT-Lizenz](LICENSE) gilt für die eigenen Skripte, Texte und selbst erstellten Teile der Zeichnungen, Platinenlayouts und 3D-Modelle. Gib den Urheberrechtshinweis und den Lizenztext bei der Weitergabe von Kopien oder wesentlichen Teilen mit.

Die [Spielsoftware](software/archives/), originale Spielinhalte, [Bilder Dritter](references/images/README.md), fremde Vorlagen und Marken sind davon ausgenommen. Das gilt auch für Bestandteile bearbeiteter Dateien.
