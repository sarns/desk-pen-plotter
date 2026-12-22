# Stifthalter mit Blattfedern

Stand: 2026-12-22. Gedruckt und am Plotter montiert, die erste Zeichnung hat damit geklappt. Der Servo sitzt um 180° gedreht im Halter, siehe [Servo um 180° gedreht](#servo-um-180-gedreht-2026-12-22). Kräfte und Federwerte sind gerechnet, nicht gemessen.

![Blattfeder-Stifthalter](images/pen-flexure.png)

## Idee

[`pen-flexure.stl`](../print/pen-flexure.stl) ersetzt Stiftmodul (P13), Stifthalter (P2), beide Stahlstifte und beide Druckfedern. Die Platte `pen-carriage.stl` (P1) bleibt unverändert.

Der Stiftblock hängt an zwei gedruckten Blattfedern (0,8 mm dick, 42 mm lang), die ihn parallel führen. Es gibt keine Gleitflächen, also kann nichts verkeilen und nichts hat Spiel. Die Blätter liefern auch den Anpressdruck.

Der Servo sitzt in x und z wie bisher, 1,5 mm weiter vorn. Das Horn zeigt jetzt nach rechts und drückt von unten gegen einen Mitnehmer am beweglichen Teil. Unten hat es Luft, dann liegt der Stift nur mit Federkraft und Gewicht auf.

## Gerechnete Werte (FEM, PETG mit E = 2000 MPa angenommen)

| Größe | Wert |
|---|---|
| Federrate am Stift | 0,73 N/mm |
| Anpressdruck bei 1 mm Vorspannung | ca. 1,1 N (0,7 N Feder + ca. 0,35 N Gewicht, geschätzt) |
| Kraft am Horn, Stift 5 mm angehoben | ca. 4,8 N, bei 12,3 mm Hebel ca. 0,6 kg·cm |
| Stellmoment MG90S laut üblichem Datenblatt bei 4,8 V | ca. 1,8 kg·cm, also rund ein Drittel genutzt |
| Nachgeben der Stiftspitze bei 1 N seitlich | 0,02 mm in x, 0,16 mm in y |
| Größte Dehnung bei 6 mm Durchbiegung | ca. 0,9 % |

Die alte Lösung braucht zum Heben gerechnet 2,7 N plus Reibung.

## Teile

- `print/pen-flexure.stl`, 1×
- `print/pen-flexure-shim.stl`, 1× (1-mm-Unterlage, hält den beweglichen Teil von der Platte weg)
- 4× M3 × 12 DIN 912 in die vorhandenen Gewindeeinsätze. Der Einsatz unten rechts bleibt frei.
- 1× M4 × 16 und 1× Mutter M4 (DIN 934) für die Stiftklemmung
- MG90S mit 2× M2 × 8 und einarmigem Horn, mindestens 12 mm von der Achse bis zur Spitze

## Druck

- PETG, kein PLA (kriecht und bricht eher an den Blättern).
- Liegt in der STL schon richtig: Rückseite auf dem Bett, ohne Stützen, 37 mm hoch.
- 0,4er-Düse, Schichthöhe 0,2. In der Vorschau prüfen, dass jedes Blatt aus zwei durchgehenden Linien besteht.
- 4 Außenlinien, 40 % Füllung. Kein Brim zwischen den Blättern.

## Zusammenbau

1. Mutter M4 von oben in den Schlitz des Stiftblocks stecken, M4 × 16 von vorn ansetzen.
2. Unterlage und Modul mit 4× M3 × 12 an die Platte schrauben. Der Block muss danach frei federn und darf die Platte nicht berühren.
3. Servostecker durch das Fenster und oben durch den Kabelschlitz führen, Servo einsetzen und verschrauben. Beim echten MG90S kommt das Kabel am achsnahen Ende heraus, deshalb zeigt die Welle nach oben (um 180° gedreht).
4. Servo mit `M3 S1500` auf Mittelstellung fahren. Horn etwa 20° rechts neben senkrecht unten aufstecken, dann festschrauben. Es darf den Mitnehmer dabei nicht berühren.
5. Mit `M5` anheben und prüfen, dass der Stift etwa 4 mm hochgeht und der Servo nicht brummt.
6. Stift locker einsetzen, Spitze aufs Papier. Block von Hand 1 mm anheben, halten und die M4-Schraube anziehen. Mehr anheben heißt mehr Druck (0,7 N je mm).

## Servowinkel

Die Winkel in diesem Abschnitt gelten nur für den ursprünglich geplanten Einbau mit der Welle nach unten. Waagerecht = 0°, nach oben positiv. Stift unten: -9° (das Horn berührt ab ca. +1°). Stift 5 mm oben: ca. +22°.

Gegenüber dem alten Halter hebt der Servo in der anderen Drehrichtung. Die Werte für grblHAL stehen im nächsten Abschnitt.

## Servo um 180° gedreht (2026-12-22)

Beim echten MG90S kommt das Kabel am achsnahen Ende heraus. Er wird deshalb mit der Welle nach oben eingesetzt (z 94,8 statt 86). Für diesen Einbau gelten statt der Winkel oben, gemessen aus der Senkrechten nach unten, nach rechts positiv (Hebelbreite 4 bis 6 mm):

| Stellung | Winkel |
|---|---|
| Hebel berührt den Mitnehmer | ca. 27–33° |
| Stift 4 mm oben (empfohlen) | ca. 41–50° |
| Stift 5 mm oben | ca. 47–56° |
| Anschlag der Säule am Servorahmen, 5,5 mm | ca. 50–60° |

Hebel bei Servomitte (1500 µs) etwa 20° nach rechts versetzt aufstecken. Nicht über 5 mm heben, sonst blockiert der Servo.

Eingestellte Werte in grblHAL (2026-12-22): Stift unten `M3 S1500`, Stift oben `M5` mit 1750 µs, also `$34=8.75`, `$30=1760`, `$36=8.8`. Brummt der Servo oben, `$34=8.6` probieren. Nach jeder Änderung Strg-X senden, siehe [grblHAL-Anleitung](../firmware/grblhal/README.md#pen).

## Geprüft

- Keine Überschneidung mit Platte, Servo-Hüllkörper und Stiften Ø 8, 10 und 12 bei 0, 1, 3 und 6 mm Durchbiegung.
- Gesamtmodell (`desk-pen-plotter.step`), vorderste Lage gy 78: 1,5 mm Luft zur linken Eckbrücke bei cx -206, 0,5 mm zur rechten bei cx 209 (alter Halter: 1,0 und 1,0 mm).
- Stiftmitte wie bisher (Ø 10 bei y = 187 im Modell), die Fahrgrenzen bleiben.

## Offen

- Einbautiefe des echten MG90S und Lage des Horns: Unter den Laschen sind 17 mm Platz bis zur Platte. Der Mitnehmer deckt 14 mm in der Tiefe ab.
- PETG gibt unter Dauerlast nach. In Pausen den Stift unten lassen oder herausnehmen, nicht über Stunden angehoben halten.
- Dauerfestigkeit der Blätter ist nicht getestet.
- Anpressdruck am gebauten Halter nicht gemessen.
- Nächste Version: Kabelschlitz am achsnahen Ende, mehr Luft zwischen Säule und Servorahmen.

Erzeugt mit [`cad/pen-flexure.py`](../cad/pen-flexure.py) (cadquery). STEP-Dateien in Einbaulage liegen daneben, für den Import in SolidCraft. Im SolidCraft-Master ist die Alternative nicht enthalten.
