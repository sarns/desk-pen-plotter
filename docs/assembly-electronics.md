# Montageanleitung Elektronik

Diese Anleitung montiert die Elektronik des Plotters auf dem Controllerhalter und bis zur anschließbaren Verkabelung.

**Sicherheit:** Führe alle Arbeitsschritte stromlos aus. Netzteil, 12-V-Stecker und USB abziehen; erst nach der abschließenden Sichtprüfung erneut einschalten. Bei der Stromversorgung zuerst Polung und Anschlüsse messen und überprüfen.

## Teile und Werkzeuge

| Position | Teil | Verwendung |
|---|---|---|
| 11 | BTT SKR Pico V1.0 | Hauptcontroller |
| 13 | Netzteil 12 V / 3 A | Versorgung über die Buchse 12/24 V des POWER-Anschlusses |
| 14 | Servo MG90S | Hub des Stiftschlitten |
| 15 | Mikroschalter KW4-3Z-3 | je einer für X- und Y-Endanschlag |
| 34 | Silikonkabel 24 AWG, schwarz/rot | Motor-, Servo- und Endschalterleitungen |
| 40 | Aderendhülsen | Netzteiladern am Schraubklemmenblock |
| 43 | JST-XH-2,54-Pigtails | Motoren, Endschalter und Servo am Board |

Zusätzlich: `controller-mount.stl` aus `print/`, vier selbstschneidende Schrauben M2.5 × 8 (Pos. 42), 200 × 2,5-mm-Kabelbinder (Pos. 38), Lötstation, Schrumpfschlauch, Seitenschneider, Abisolierwerkzeug und Multimeter.

## Montageablauf

### Schritt 1 – Controllerhalter montieren

Montiere den gedruckten `controller-mount` hinter dem hinteren Profil. Befestige ihn mit den vorgesehenen M5-Hammermuttern und M5-Schrauben in der Nut, so dass die Achse der Platine hinter dem Profil liegt. Die Montagefläche soll fest und ohne Spiel sitzen; die Kabelauslässe bleiben frei.

Der Halter ist für die Montage liegend gedruckt und benötigt keine Stützen. Die Öffnung in der Grundplatte dient als Durchbruch für Kabel.

### Schritt 2 – SKR Pico mit vier Abstandshaltern montieren

Richte das Board der Position 11 auf dem Controllerhalter aus: Die Motorstecker X und Y zeigen nach hinten, die Endschalterreihe zeigt zum Rahmen, POWER, USB-C und SERVOS zeigen zur rechten Seite.

Setze auf die vier vorgesehenen Befestigungspunkte je einen 6-mm-Abstandshalter. Die Bohrungen liegen am 58 × 49-mm-Raster bei x = -99 / -41 und y = 491,5 / 540,5 relativ zum CAD-Koordinatensystem. Befestige die Platine mit vier selbstschneidenden Schrauben M2.5 × 8. Die Unterseite bleibt in den Abstandshaltern freistehend; überdrehe die Schrauben nicht.

**DIAG-Jumper entfernen (stromlos, vor dem Verdrahten):** Entferne die X-DIAG- und Y-DIAG-Jumper unter den X- und Y-Treibersteckern, bevor die Endschalter eingesteckt werden und vor dem ersten Einschalten. Sie würden die TMC2209-DIAG-Ausgänge mit den Endanschlagspins verbinden; bei Hardware-Endschaltern dürfen sie nicht eingesteckt bleiben.

![Montageübersicht Elektronik](images/assembly-electronics.svg)

### Schritt 3 – Netzteil anschließen

Ziehe das Netzteil aus der Steckdose und trenne den DC-Stecker 5,5 × 2,1 mm am Kabel ab. Messe vor dem Abtrennen die Polarität mit einem Multimeter: Bei der 5,5 × 2,1-mm-Buchse ist der Innenkontakt üblicherweise plus. Bestätige Plus und Minus an den abgetrennten Adern erneut.

Crimpe auf beide Adern Aderendhülsen (Pos. 40). Klemme plus an **12/24V** und minus an **GND** der POWER-Klemme. Lege die Leitung über einen Kabelbinderschlitz im Halter und sichere sie gegen Zug. Die Platine hat keine dokumentierte Verpolschutzfunktion; wiederhole die Polungsmessung vor dem Einschalten.

### Schritt 4 – JST-XH-Pigtails vorbereiten

Verwende die Pigtails der Position 43. Prüfe an jedem Gehäuse die Stift 1-Markierung und die Printbeschriftung des Boards. Die Adernfarben von Fertigkabeln können variieren; die Pinreihenfolge ist maßgebend.

- Motor X und Y: vierpolige JST-XH-Stecker.
- X-STOP und Y-STOP: dreipolige Stecker; nur das Signal und GND werden am Schalter genutzt. Entferne den 5-V-Kontakt samt Ader vollständig aus dem Gehäuse (Grund siehe Schritt 6).
- Servo: dreipoliger Stecker für Signal, 5 V und GND.

Halte für alle Verbindungen Ersatz-Pigtails bereit. Beschrifte Motorpaare, Signale und GND nach Fertigstellung eindeutig.

### Schritt 5 – Motorleitungen anschließen

Schließe Motor A, hinten links, an **X** und Motor B, hinten rechts, an **Y** an. Prüfe vor dem Löten mit dem Multimeter je Motor die beiden Wicklungen (typisch ungefähr 1,5 Ω):

- Wicklung 1: **1B / 1A** – schwarze und grüne Motorader bilden ein Paar.
- Wicklung 2: **2A / 2B** – rote und blaue Motorader bilden ein Paar.

Pinfolge am Stecker nach BTT-Schaltplan, im Pin-Diagramm von links nach rechts: **1B, 1A, 2A, 2B** (Pin 4 bis Pin 1); vorgeschlagene Farbfolge: schwarz, grün, rot, blau. Das BTT-Pin-Diagramm druckt 2B, 1B, 1A, 2A und widerspricht dem Schaltplan; es gilt der Schaltplan. Brummt der Motor nur, sind die Adern der beiden Wicklungen vermischt: die beiden mittleren Adern tauschen.

Verlängere jede Motorleitung bei Bedarf mit Silikonkabel Pos. 34 auf ungefähr 400 mm für Motor A und 550 mm für Motor B. Lote die Übergänge je Motorpaar, markiere die Wicklungen mit Schrumpfschlauch und isoliere alle offenen Stellen vollständig. Drehrichtung wird später in der Firmware eingestellt; vertausche dafür nicht einzelne Wicklungsadern.

Stecke die vierpoligen Pigtails in X bzw. Y. Die Kabel laufen später in der oberen Bahn an der Rückseite, nicht zusammen mit den Signalkabeln.

### Schritt 6 – Endschalter anschließen

Die beiden Schalter der Position 15 sind **NC** (geschlossen ohne Betätigung). Verwende an jedem Mikroschalter C und NC:

- X-Schalter: X-STOP, GPIO4 und GND.
- Y-Schalter: Y-STOP, GPIO3 und GND.

Entferne den 5-V-Kontakt samt Ader vollständig aus dem dreipoligen Gehäuse; nur abschneiden reicht nicht. Der 5-V-Pin hat keine eigene Sicherung, und gelangt die 5-V-Ader an den Schalter, kann der geschlossene NC-Kontakt sie mit GND kurzschließen (am 2026-12-20 ging beim Einstecken des X-Endschalters die Board-LED aus; vermutlich aus diesem Grund). Lege Signal und GND verdrillt. Prüfe mit einem Ohmmeter: Ruhekontakt leitend, betätigt sperrend. Ein Kabelbruch muss an dieser Stelle ebenfalls als ausgelöst erkannt werden.

Den X-Schalter am linken Gantry-Ende so montieren, dass die linke Wagenkante ihn betätigt. Den Y-Schalter am hinteren Profil montieren und mechanisch gegen Verdrehen sichern.

### Schritt 7 – Servo anschließen

Montiere den Servo MG90S Pos. 14 am Stiftschlitten. Verbinde:

| Board SERVOS | Servo |
|---|---|
| Signal, GPIO29 | orange/gelb |
| 5 V | rot |
| GND | braun/schwarz |

Der Originalservoanschluss hat etwa 25 cm Leitung. Lote am Ende der X-Kette eine Verlängerung aus 3-adrigem Silikonkabel Pos. 34 mit der Zielgesamtlänge 1,7 m an. Schrumpfschlauch isoliert die Lötkante. Die Lötstelle liegt außerhalb der beweglichen Kette. Bei 5-V-Tastproblemen kann später ein 470-µF-Stützkondensator am Servo hinzugefügt werden.

### Schritt 8 – Kabelführung und Zugentlastung

Verlege die Kabel nach dem festgelegten Verlauf:

1. Servo und X-Endschalter liegen in der X-Kette und werden am beweglichen Ende gemeinsam zugentlastet.
2. Beide Adern des X-Endschalters und die drei Servoadern laufen am linken Y-Kettenende zusammen.
3. Die Y-Kette führt zur linken Profilaußenseite. Von dort läuft das Signalkabelbündel in der linken Nutenreihe zu y = 460.
4. Am hinteren linken Eck durch die vorgesehene 8 × 7-mm-Kabelöffnung, danach unter Motor A hindurch zur Rückseite.
5. Auf der Rückseite liegen die Signalkabel in der unteren Bahn (z ≈ 4 mm) und die Motorleitungen in der oberen Bahn (z ≈ 16 mm). Der Abstand beträgt 12 mm.
6. Befestige die zwei Bahnen mit gedruckten Doppelbahn-Clips und M5-Hammermuttern (`cable-clip`, P16) bei x = -185, -140, 50, 120, 190 (bei x = 190 um 180° gedreht) und links außen bei y = 290, 345, 395; am hinteren Profil sind zusätzliche Clips vorgesehen. Über Motorhalter bzw. Gürtel hinweg dürfen keine Kabel hinausragen.

Verwende Kabelbinder Pos. 38:

- drei am Gantry-Profil, bei x ≈ -20, -100, -180, jeweils locker um das Profil;
- je einer direkt an den Enden der X- und Y-Schleppkette, 20–25 mm vor dem ersten Kettenglied;
- je ein Kabelbinder 20–30 mm vor den Boardsteckern am Controllerhalter;
- je ein Kabelbinder an der POWER-Leitung am Netzteilklemmen-Schlitz.

Die beweglichen Kabel dürfen in der Kette nicht mit Kabelbindern zusammengefasst werden. Halte einen leichten Überschuss in der Kette; beim maximalen Verfahrweg dürfen keine Leitungen spannen. Mindestbiegeradius: 18 mm im Modell, 10 × Leiterdurchmesser für flexible Silikonadern.

### Schritt 9 – Erstprüfung und Stromaufnahme

Vor der Inbetriebnahme:

1. Netzteil und USB trennen.
2. Alle Stecker an X, Y, X-STOP, Y-STOP und SERVOS auf richtige Reihenfolge prüfen.
3. Motorwicklungen und Kühlung kontrollieren.
4. Polung an der POWER-Klemme messen.
5. Jede Kabelzugsicherung auf freien Steckzugang prüfen.
6. Platte, Motoren und Beltlaufzone visuell von Kabeln freimachen.
7. Prüfen, dass die X-DIAG- und Y-DIAG-Jumper entfernt sind (Schritt 2).

Erst nach dieser Prüfung Netzteil anschließen. Dann erst USB anschließen und die Hardware per Firmware prüfen. Bei normal geschlossenen Endschaltern darf grblHAL in Ruhe keinen Endschalter als ausgelöst melden. Die Prüfschritte stehen in der [grblHAL-Anleitung](../firmware/grblhal/README.md#first-start).

## Anschlussübersicht

| Boardanschluss | Anschluss |
|---|---|
| X | Motor A, hinten links, vierpoliger JST-XH-Pigtail |
| Y | Motor B, hinten rechts, vierpoliger JST-XH-Pigtail |
| X-STOP, GPIO4/GND | X-Endschalter, NC, dreipoliger Pigtail |
| Y-STOP, GPIO3/GND | Y-Endschalter, NC, dreipoliger Pigtail |
| SERVOS, GPIO29/5 V/GND | Servo MG90S, dreipoliger Pigtail |
| POWER | 12/24 V plus, GND minus; Netzteil 12 V / 3 A |
| USB-C | Datenleitung zum PC |

Weitere Details stehen in [`wiring.md`](wiring.md) und [`adr/0024-btt-skr-pico.md`](adr/0024-btt-skr-pico.md).
