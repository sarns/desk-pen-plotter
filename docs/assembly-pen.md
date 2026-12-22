# Montage: Stiftschlitten und Gantry

Diese Anleitung montiert die Stifteinheit auf der bereits aufgebauten X-/Y-Achse. Die Antriebe, Endschalter und die Verkabelung werden hier nicht eingestellt. Das Servokabel und die X-/Y-Schleppketten werden in einer späteren Verkabelungsmontage angeschlossen; beide sind in dieser Anleitung ausgeschlossen.

**Hinweis (2026-12-22):** Am Plotter ist statt P13, P2, Stahlstiften und Druckfedern inzwischen ein einteiliger Stifthalter mit Blattfedern montiert; der Servo sitzt darin um 180° gedreht. Für ihn gelten statt der Schritte 3 bis 6 und der Servowinkel in Schritt 7 die Anleitung [Stifthalter mit Blattfedern](pen-flexure.md). Die Schritte 1 und 2 bleiben gleich.

## Gedruckte Teile und beschaffte Teile

Die gedruckten Teile aus der [BOM](bom.md#printed-parts):

| Kennzeichnung | Teile | Menge | Zweck |
|---|---|---:|---|
| P1 | `pen-carriage.stl` | 1 | Basisschlitten: Platte am X-Wagen, Riemenklemmturm, Kettenplatte, 5 Gewindeeinsätze M3 |
| P13 | `pen-module.stl` | 1 | Stiftmodul: Laschen für die Stahlstifte und Servoaufnahme, wird an P1 geschraubt ([ADR 0028](adr/0028-two-part-pen-carriage.md)) |
| P2 | `pen-holder.stl` | 1 | Vertikal geführter Stifthalter |
| P3 | `gantry-bracket-left/right.stl` | 1 Paar | Verbindung zwischen Y-Schlitten und Gantryprofil |
| P4 | `gantry-plate-left/right.stl` | 1 Paar | C-förmige Rollenhalter am Gantryprofil |
| P5 | `motor-mount-left/right.stl` | 1 Paar | Motormontage; nicht Bestandteil dieser Stiftbaugruppe |

Zusätzlich:

- Pos. 14: 1 × Servo MG90S
- Pos. 28: 2 × Stahlstift Ø 3 × 45 mm; 2 × M2 × 8 für das Servo; 1 × M4 × 16 für die Stiftklemmung
- Pos. 41: 2 × Druckfeder, Draht 0,3 mm, Außen-Ø 4 mm, Länge 18 mm
- P4-Befestigung: 4 × M4 × 10 Senkkopf + 4 × Nut-Mutter M4, Schlitz 6
- P3 am Gantryprofil: 7 × Senkschraube M5 × 10 (Pos. 20) + 7 × Hammermutter M5, Schlitz 6 (Pos. 30); links 4, rechts 3
- P3 am Y-Schlitten: je 3 × Senkschraube M3 × 8 (DIN 7991)
- P1 am X-Schlitten: 4 × Senkschraube M3 × 12 (DIN 7991, 20 × 20-mm-Lochbild)
- Riemenklemmturm P1: 4 × M3 × 10
- P13 an P1: 5 × Zylinderschraube M3 × 12 (DIN 912) + 5 × Gewindeeinsatz M3 × 5,8 (Pos. 23) in P1

Nicht verwenden: Kabelkette, Servokabel, Endschalterkabel und deren Befestigungsteile. Die Kettenschritte kommen später.

![Explosionsansicht der Stiftbaugruppe](images/assembly-pen.svg)

## 1. Gantry-Zubehör montieren

1. Setzen Sie P4 links und rechts auf das 500-mm-Gantryprofil.
2. Befestigen Sie jede P4 mit zwei M4 × 10-Senkkopfschrauben und M4-Nutmutter im oberen Schlitz. Die Positionen sind am Profil der linken bzw. rechten Platte zu folgen.
3. Montieren Sie die Rollen gemäß [docs/design.md](design.md#gantry-plates). Die Rolle und die Distanzhülse werden von vorne eingeschoben; die M5 × 30-Schraube kommt von oben, die M5-Mutter sitzt in der sechseckigen Tasche der unteren P4.
4. Verschrauben Sie P3 links und rechts mit den Y-Schlitten: je 3 × M3 × 8 Senkkopf am Y-Schlitten.
5. Befestigen Sie P3 mit Senkschrauben M5 × 10 und Hammermuttern M5 am Gantryprofil: links 4 (2 unten, 2 an der Rückwand), rechts 3 (2 unten, 1 an der Rückwand). Ziehen Sie nur so fest, dass die Mutter nicht blockiert und P3/P4 später noch rechtwinklig ausgerichtet werden können.
6. Prüfen Sie, ob P3/P4 links und rechts symmetrisch sitzen und das Gantryprofil am Y-Körper frei gleiten kann.

P5 wird nicht in diesem Schritt eingebaut. P5 sind die separaten linken/rechten Motormontagen für den Antrieb.

## 2. P1 (Basisschlitten) am X-Schlitten befestigen

Vor dem Anschrauben: die 5 Gewindeeinsätze M3 von vorn mit dem Lötkolben in die Ø-4-Bohrungen der P1-Platte einschmelzen, bündig mit der Vorderseite.

1. Legen Sie P1 mit dem Riemenklemmturm zum Gantry nach hinten.
2. Richten Sie das 20 × 20-mm-Lochbild von P1 mit dem X-Schlitten aus.
3. Ziehen Sie P1 mit 4 × M3 × 12 Senkkopf gleichmäßig fest. Die Köpfe liegen ganz in den Senkungen.
4. Führen Sie die vier Riemenenden in die beiden Ebenen des Klemmturms ein. Die Zahnung des Riemens muss in die entsprechende Nut greifen.
5. Verschließen Sie jede Ebene mit 2 × M3 × 10. Ziehen Sie die Klemmschrauben erst fest, nachdem beide Riemenenden gleichmäßig gespannt sind.

Ab hier kann die XY-Bewegung ohne Stiftmodul getestet werden (Riemen, Motoren, Endschalter, Referenzfahrt, Verfahrgrenzen). Das Stiftmodul P13 wird erst danach angeschraubt; Riemen und X-Wagen-Schrauben bleiben dabei unberührt.

## 3. P2, Federn und Führungsstifte in P13 montieren

Das Stiftmodul P13 wird am Tisch komplett bestückt (Schritte 3 und 4) und danach als Einheit an P1 geschraubt (Schritt 5). Die Montage der Stifte erfolgt von unten. Ohne diese Reihenfolge können die Pins nicht vollständig eingesetzt werden.

Vorher die beiden Führungslöcher von P2 (gedruckt Ø 2,8) mit einem 3,1-mm-Bohrer von Hand oder langsam laufend aufbohren, bis P2 leicht und ohne Wackeln auf einem Stahlstift gleitet.

1. Setzen Sie je eine Pos.-41-Feder in die 5-mm-Taschen von P2.
2. Schieben Sie P2 zwischen die unteren und oberen Laschen von P13.
3. Drücken Sie P2 gegen die Federn etwa 3 mm nach unten. Die Nut für den Stift am Horn muss dabei frei zugänglich bleiben.
4. Halten Sie P2 in dieser Stellung. Die 45-mm-Stifte sind nicht zu kürzen.
5. Führen Sie einen leicht angefasteten Stahlstift Ø 3 × 45 mm von unten durch die untere Lasche, P2 und die Feder in das obere Sackloch. Wiederholen Sie dies für die zweite Seite.
6. Schieben Sie beide Stifte bis zum Anschlag in die oberen Blindlöcher. Unten verbleibt jeweils 1 mm Abstand zur Lasche. Seit 2026-12-21 werden die Stifte eingeklebt (Bohrungen Ø 3,4): einen Tropfen Klebstoff (z. B. 2K-Epoxid) ins obere Blindloch geben und die Stiftstelle in der unteren Lasche von unten benetzen. Kein Kleber auf den Stiftabschnitt zwischen den Laschen, sonst klemmt P2. Vor dem Aushärten prüfen, dass P2 frei gleitet.
7. Ziehen Sie P2 nicht zusätzlich fest; P2 muss entlang der Stifte gleiten.

## 4. Servo und Horn montieren

1. Führen Sie den Servostecker von vorn durch das Servofenster von P13 und oben durch den Kabelschlitz nach außen. Setzen Sie dann das MG90S-Servo (Pos. 14) mit der Welle nach unten in die Servoaufnahme.
2. Befestigen Sie das Servo mit 2 × M2 × 8.
3. Setzen Sie das Servo-Horn zentriert auf die Servoachse.
4. Stecken Sie den kleinen Stift des Servo-Horns in die Längsnut von P2. Das Horn darf erst eingesetzt werden, wenn P2 und die beiden Stahlstifte vollständig montiert sind.
5. Prüfen Sie von Hand: P2 bewegt sich nach unten und oben, ohne die Laschen zu verklemmen. Das Horn soll die Federkraft überwinden und P2 beim Hub nach oben ziehen.
6. Wenn ein Kabel bereits am Servo befestigt ist, nur in der späteren Verkabelungsphase anschließen oder mitführen. Die Kabelmontage gehört nicht zu diesem Schritt.

## 5. P13 an P1 schrauben

1. Setzen Sie das bestückte P13 mit der flachen Rückseite an die Vorderseite der P1-Platte.
2. Schrauben Sie P13 mit 5 × M3 × 12 von vorn in die Gewindeeinsätze: zwei unten in den seitlichen Pfosten, drei im oberen Block.
3. Prüfen Sie, ob P2 weiterhin frei auf den Stiften gleitet und die Pfosten nicht berührt (1 mm Luft je Seite).

## 6. Stiftklemme montieren

1. Führen Sie einen Stift mit Ø 8–12 mm in den V-Sitz von P2 ein.
2. Ziehen Sie die M4 × 16-Klemmschraube gleichmäßig fest. Die Schraube darf den Stift nicht verformen.
3. Prüfen Sie, ob der Stift gerade steht und in P2 gehalten wird.

## 7. Funktion und Endlagen prüfen

1. Bewegen Sie P2 mit dem Servo langsam auf die untere und obere Endlage.
2. Unten soll der Hornstift in der Nut frei hängen; P2 wird über die beiden Federn gegen das Papier gedrückt.
3. Oben soll der Stift etwa 5 mm angehoben sein.
4. Stellen Sie die Endpunkte erst nach dem Anschließen der Elektronik mit `M3 S…` (Pulsbreite in µs) ein, siehe [grblHAL-Anleitung](../firmware/grblhal/README.md#pen):
   - Pen unten: etwa `servo = -20°`
   - Pen oben: etwa `servo = +20°`
5. Kontrollieren Sie die P1-Riemenklemmen, die fünf P13-Schrauben, P3/P4-Schrauben und P2-Führung auf Spiel oder Verklemmen.

## Referenz

- Ausführungsdetails: [docs/design.md – Pen carriage](design.md#pen-carriage)
- Befestigungslängen: [docs/design.md – Fasteners per assembly](design.md#fasteners-per-assembly)
- Vollständige Positionen und Mengen: [docs/bom.md – Printed parts](bom.md#printed-parts)
