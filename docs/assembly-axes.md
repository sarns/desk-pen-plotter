# Montageachsen – Explosionsphasen

Diese Anleitung ergänzt [design.md](design.md) und die [Stückliste](bom.md). Die Darstellung oben ist eine Richtdarstellung: Maße und Lage stimmen mit den Profilen, MGN-Schienen und CoreXY-Bahnen überein. Bei Abweichungen gelten die genannten Details aus `design.md`.

![Explosionsphasen der Achsen](images/assembly-axes.svg)

## Phase 1 – Motorhalter und Motoren

**Rahmenabstützung:** Je Motorhalter P5 werden zwei 2020-Seiten-/Hinterschienen vorbereitet. P5 wird zuerst am Rahmen befestigt, danach wird Pos. 6 eingesetzt. Die Flanschschrauben der Motoren werden erst nach dem Einsetzen zugänglich.

| Bauteil | Position / Menge | Befestigung |
|---|---:|---|
| Motorhalter links/rechts | P5, 2 Stück | je 3 × M5 × 10 senkkopf + M5-Hammermutter: 1 × hintere Nut des Rückprofils, 2 × äußere Nut des Seitenprofils (Eckwange) |
| NEMA17 | Pos. 6, 2 Stück | M3 × 8 senkkopf |
| GT2-Riemenscheibe | Pos. 8, 2 Stück | 20T / 5-mm-Bohrung auf Motorwelle, Wellenzapfen festsetzen |
| Hintere Umlenkrolle | Pos. 9, je Motorseite passend | M5-Achse durch Eckbrücke in Gewindeeinsatz/Motorhalter |
| Eckbrücken | P7, 2 Stück | M3 × 10 + Gewindeeinsatz M3 am Fuß zum Motorhalter |

Der linke Motorhalter trägt die Rolle für Riemen B; der rechte Motorhalter trägt die Rolle für Riemen A. Die Profile haben kein Gewinde in der Mittelbohrung, deshalb greift jeder Motorhalter mit einer Eckwange um die hintere Rahmenecke und wird nur über Hammermuttern befestigt ([ADR 0026](adr/0026-motor-mount-hammer-nuts.md)). Erst den Rahmen fertig verschrauben: Der Kopf der Eckschraube M5 × 30 sitzt im Freistich Ø 11 der Wange und bleibt mit dem Inbus erreichbar. Hammermuttern vorher in die äußere Nut des Seitenprofils (zwei) und in die hintere Nut des Rückprofils (eine) eindrehen, Halter ansetzen, Feder der Wange in die Nutöffnung, Halter gegen die Profilenden drücken und festziehen. M5 × 10 nicht länger wählen (ADR 0021).

## Phase 2 – Y-Schienen und vordere Umlenkung

| Bauteil | Position / Menge | Befestigung |
|---|---:|---|
| MGN12H Y-Schienen | Pos. 3, 2 × 400 mm | M3 × 8 + M3-Schlitzmutter, Teilung 25 mm, jedes zweite Loch |
| Umlenkblöcke | P6, 2 Stück | je 2 × M5 × 10 + M5-Hammermuttern in der oberen Nut, 15 mm Abstand; Gabel fasst den Schienenanfang |
| Schienenendstücke hinten | P12, 2 Stück | je 1 × M5 × 10 senkkopf + M5-Hammermutter in der oberen Nut hinter dem Schienenende |
| Vordere Rollen | Pos. 9, 2 Stück | M5 × 16; 1-mm-Unterlegscheibe; Gewindeeinsatz M5 in P6 |
| Flache Umlenkrollen | Pos. 10, 2 Stück | je Gantryseite; flache Bahn für den zurücklaufenden Riemen |

P6 sitzt in der oberen Nut des jeweiligen Seitenprofils. Die zweite Schraube wird in einen 5-mm-Fuß hinter dem Block gesetzt. Eine Federkeilleiste 5,8 × 1,5 mm über die Nutöffnung verhindert Verdrehen, lässt P6 aber für die Spannung in Y verschieben.

Die 400-mm-MGN12H-Schienen (Pos. 3) bilden die Y-Achse. Die Schienenenden, das Y-Schalterende sowie die Profilanschläge sind beim Einbau beizubehalten. Die Zwangspositionierung erfolgt nicht durch eine weitere Klemmschraube, sondern durch die Zwei-Punkt-Abstützung von P6. Seitlich zentriert wird jede Schiene an beiden Enden: vorn durch die Gabel am P6, hinten durch P12 ([ADR 0027](adr/0027-rail-centering.md)). Reihenfolge: P6 und P12 lose setzen, Schiene einlegen, P6 und P12 festziehen, dann die M3-Schrauben der Schiene von der Mitte nach außen anziehen.

## Phase 3 – Gantry und X-Schiene

| Bauteil | Position / Menge | Befestigung |
|---|---:|---|
| Gantryprofil 2020 | Pos. 2, 500 mm | mit P3/P4 als Querträger |
| MGN12H X-Schiene | Pos. 4, 1 × 500 mm | M3 × 8 + M3-Schlitzmuttern, Teilung 25 mm |
| Gantryhalter | P3, 2 Stück | je 3 × M3 × 8 Senkkopf (DIN 7991) zum Y-Wagen (das innere vordere Loch des Wagens bleibt frei); M5 × 10 Senkkopf + M5-Hammermutter ins Gantryprofil: links 4 (2 unten, 2 Rückwand), rechts 3 (2 unten, 1 Rückwand) |
| Gantryplatten | P4, 2 Stück | M4 × 10 + M4-Schlitzmuttern; zwei Schrauben je Platte |

P3 verbindet den Y-Wagen mit dem 500-mm-Gantryprofil ([ADR 0029](adr/0029-gantry-brackets-with-walls.md)). Reihenfolge: P3 mit 3 × M3 × 8 auf den Y-Wagen schrauben, Hammermuttern in die untere und hintere Nut des Profils setzen, Profil zwischen Lippe und Rückwand legen und links an die Stirnwand schieben, dann erst die M5 unten und an der Rückwand anziehen. Der X-Endschalter wird auf die zwei Stifte der Konsole des linken P3 geschoben, Kontaktfahnen nach außen, Hebel zum Schlitten ([ADR 0030](adr/0030-endstop-switch-on-pins.md)). P4 ist die C-förmige Rollenaufnahme an jedem Profilende. Die beiden M4 × 10-Senkkopfschrauben je Platte sitzen bei x = ±236,5 und ±226 mm, 10,5 mm auseinander. Die Rolle und die Distanzhülse werden von vorne eingeschoben; die M5 × 30-Achse kommt von oben, die M5-Mutter sitzt in der Sechskant-Tasche der unteren Platte.

Die X-Schiene (Pos. 4) liegt auf dem Gantryprofil. Wegen der zwei Y-Wagen muss die X-Schiene freizügig montiert werden, bevor P4 und die Riemenklemmen am Stiftschlitten endgültig festgezogen werden.

## Phase 4 – Rollen und Riemen

### Rollenübersicht

| Rolle | Pos. | Zahl | Lagerung |
|---|---:|---:|---|
| Zahnrad-Umlenkrollen | 9 | 6 | 20T, 5-mm-Bohrung, Doppelkugellager |
| Glatte Umlenkrollen | 10 | 2 | Ø 12 angenommen, 5-mm-Bohrung |
| Motorriemenscheiben | 8 | 2 | 20T, 5-mm-Bohrung |

Alle Umlenkrollen laufen auf einer festen M5-Achse; die Rollen sind mit 1-mm-/1,5-mm-Scheiben und Ø-8-mm-/5,3-mm-Distanzhülsen höhenzentriert. Die Doppellager berühren nur ihren Innenring. An den vorderen Umlenkblöcken und den hinteren Rollen am Motorhalter sitzen dafür gedruckte Stufenscheiben P14 (Bund zur Rolle, 1,0 mm unten, 1,5 mm unter dem Kopf; Schraube mit mittelfester Schraubensicherung). Die Motorriemenscheiben sitzen auf der Motorwelle und laufen in den Motorlagerungen.

### CoreXY-Riemenbahn

Die beiden GT2-Riemen liegen in getrennten Ebenen übereinander und kreuzen sich nicht.

- **Riemen A:** Stiftschlitten → linke Gantry-Rolle → Motor A (hinten links) → hintere Rolle rechts → vordere Rolle rechts (180°) → rechte Gantry-Rolle → Stiftschlitten.
- **Riemen B:** spiegelbildlich zu A.

Die Riemenenden werden in den beiden Schlitzpaaren des Stiftschlittens (Basisschlitten P1) mit je M3 × 10 festgeklemmt. Für den ersten XY-Test genügt P1 allein; das Stiftmodul P13 mit Servo, Federn und Stifthalter wird später angeschraubt ([ADR 0028](adr/0028-two-part-pen-carriage.md), [assembly-pen.md](assembly-pen.md)). Die GT2-Zahnung muss in den Zahnrillen sitzen. Nach dem Festklemmen werden die Riemenbahn und die Ebenen auf Verdrehung geprüft.

### Spannung

1. Die P6-Frontblöcke werden vor dem endgültigen Anziehen der Befestigung um wenige Millimeter nach vorne in die Profilschlitze geschoben.
2. Den Riemen zunächst von Hand in beide Ebenen einlegen; keine Zähne oder Lager verklemmen.
3. P6 alternierend nach vorne verschieben, bis der Riemen gleichmäßig gespannt ist. Beide Seiten im Wechsel prüfen.
4. P6 mit zwei M5 × 10-Kapfschrauben je Seite gegen Verdrehen sichern.
5. Erst danach die Riemenklemmen am Stiftschlitten festziehen und die Enden prüfen.

Ziel ist eine gespannte, gerade Bahn ohne Riemenlauf auf eine Kante. Übermäßige Spannung vermeiden: Die Motorlager, vorderen einseitig getragenen Rollen und die MGN-Wagen dürfen nicht zusätzlich belastet werden.

## Befestigungscheck

- M5-Hammermuttern: P5-/P6-/P7-Montage, Motorhalter, Umlenkblöcke, Pos. 30/ weitere M5-Anwendungen.
- M3-Schlitzmuttern: 26 Stück + 2 Reserve für die MGN-Schienen (Pos. 18); Montage mit M3 × 8 alle 25 mm, jedes zweite Loch.
- M4-Schlitzmuttern: 4 Stück für P4; M4 × 10-Senkkopfschrauben.
- Hintere Rollen: M5 × 25 links und M5 × 35 rechts durch die Eckbrücken, je nach Seite.
- Gantry-Rollen: M5 × 30 + M5-Mutter AF 8 in P4.
- Vordere Rollen: M5 × 16 in P6, mit M5-Gewindeeinsatz.
- Keine Senkkopfschraube im Nutgrund mit zu langem Gewinde verwenden; zu lange Schrauben stoßen in der Nut an, bevor sie festziehen.
