# Masse von Brett und Spielstein

## Spielstein

Der Yvio-Spielstein misst an der breitesten Stelle **35,5 mm** und ist **10 mm** hoch. Prüfe die Aufnahme im Schiff anhand der [bemassten Seitenansicht](Yvio-Spielstein-Seitenprofil.pdf). Die 41,62 mm in der [Modelltabelle](../../components/ships/README.md) bezeichnen die gesamte Breite des Schiffs.

<img src="../../references/photos/token-profile-sketch.jpg" alt="Roter Yvio-Spielstein neben der handgezeichneten Seitenansicht mit Durchmessern und Höhen" width="360">

Die [Unterseite der Karavelle](../../references/photos/karavelle-base-bottom.jpg) zeigt den eingesetzten Stein und die kleine Aussparung am Rand des Sockels.

## Brett

Importiere [Gameboard.dxf](Gameboard.dxf) in Millimetern bei 1:1. Prüfe die Gesamtbreite von 560 mm und die Position der Fugen bei 280 mm. Die Verbindungsnasen machen die [einzelnen Platinen](../pcbs/README.md) in einer Richtung rund 5,05 mm länger.

### Löcher für die Konsolenfüsse

Die vier Löcher haben im Gerber-Umriss jeweils **13 mm Durchmesser**. Miss von Lochmitte zu Lochmitte. Die obere Reihe bei der Kompassrose ist enger als die untere. So kannst du die Platinen auch von der unbedruckten Seite aus sortieren.

| Reihe | Abstand zwischen den Lochmitten | Abstand zur waagrechten Fuge |
| --- | ---: | ---: |
| Oben (UL und UR) | 63,98 mm | 55,43 mm oberhalb |
| Unten (BL und BR) | 126,26 mm | 33,56 mm unterhalb |

Die Werte stammen aus `Gerber_BoardOutlineLayer.GKO` der vier Viertel und sind auf 0,01 mm gerundet.

In Vectric kannst du die [Brettkontur](Gameboard.crv3d) separat oder das [Brett mit Spulen](Gameboard_Coils.crv3d) öffnen.
