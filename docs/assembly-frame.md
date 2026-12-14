# Rahmenmontage

Diese Anleitung behandelt nur den Grundrahmen aus 2020-Profilen. Y-Schienen,
Antrieb, Achsen und Controller werden später montiert und sind hier nicht
Bestandteil.

## Teile und Befestigung

- **BOM Pos. 1:** vier 2020-Profile mit Nut 6, je 460 mm: zwei Seitenprofile
  sowie Vorder- und Rückprofil. Zusammen ergibt die Konstruktion außen
  500 × 460 mm (siehe [Design](design.md#dimensions) und
  [ADR 0005](adr/0005-aluminium-extrusion-frame.md)).
- **BOM Pos. 33:** vier gleiche 20 × 20-Winkelverbinder für Nut 6, je einer
  an der Innenseite jeder Ecke.
- **BOM Pos. 21:** vier DIN 912 M5 × 30-Kopfschrauben für die vier
  Stirnseitenverbindungen des Rahmens. Die übrigen vier der acht gelisteten
  Schrauben sind für die Gantry-Rollen vorgesehen.
- **Winkelbefestigung:** je Winkel zwei M5 × 8-Schrauben und zwei
  M5-Hammermuttern in Nut 6, entsprechend der Konstruktion. Pos. 33 ist laut
  BOM-Produktbild als Satz mit je zwei Schrauben und Hammermuttern beschrieben;
  die Schraubenlänge ist dort jedoch nicht angegeben. Pos. 21 führt M5 × 8
  ausdrücklich für eine andere Stelle (Y-Kettenhalter) auf, Pos. 30 zählt die
  Hammermuttern für die Winkel als im Satz Pos. 33 enthalten. Vor der Montage
  Lieferumfang und Länge prüfen; fehlende Teile nicht stillschweigend aus
  Pos. 21 oder 30 herausrechnen.

Für den Rahmen sind keine nummerierten Druckteile P1–P11 vorgesehen. Die
gedruckte Bohrlehre `drill-jig-2020.stl` ist ein Hilfswerkzeug, kein
Rahmenbauteil und nicht als P-Teil in der BOM gelistet.

## Montagefolge

1. **Profile prüfen und vorbereiten.** Lege die vier 460-mm-Profile als
   Rechteck aus: Die Seitenprofile liegen zwischen Vorder- und Rückprofil;
   deren Stirnseiten treffen auf die Seitenprofile. Prüfe vor dem Gewindeschneiden
   den Kernlochdurchmesser der Profile. Laut Design ist für die Verbindung an
   jedem Ende des Vorder- und Rückprofils ein etwa 15 mm tiefes M5-Gewinde
   vorgesehen. Die Querbohrungen der Seitenprofile liegen jeweils 10 mm vom
   Ende und mittig. Verwende für die Lage die gedruckte Bohrlehre und bohre
   die beiden Endbohrungen jedes Seitenprofils durch dasselbe Flächenpaar.
   Das sind Bearbeitungsschritte; die Bohrlehre ersetzt keine Prüfung des
   konkreten Profils.
2. **Rahmen lose verbinden.** Richte die vier Profile zum Rechteck aus. Führe
   an jeder Ecke eine DIN 912 M5 × 30 von außen durch die Querbohrung des
   Seitenprofils in das M5-Gewinde des Vorder- bzw. Rückprofils. Setze an jeder
   Ecke innen einen Pos.-33-Winkel an. Befestige dessen beide Schenkel mit je
   einer M5 × 8 und einer M5-Hammermutter in den inneren Nuten der angrenzenden
   Profile. Erst alle Verbindungen ansetzen, noch nicht endgültig festziehen.
3. **Rechtwinkligkeit prüfen und festziehen.** Miss die beiden Diagonalen des
   Rahmens und korrigiere die Lage, bis sie gleich lang sind. Prüfe zusätzlich,
   dass die Profile bündig anliegen und die Außenmaße dem vorgesehenen
   500 × 460 mm entsprechen. Ziehe danach die vier Stirnschrauben und die
   Winkelbefestigungen fest. Die Unterlagen geben kein Drehmoment vor.
4. **Rahmenmontage beenden.** Prüfe, dass alle vier Winkel innen sitzen und
   keine Verbindung lose ist. Y-Schienen und übrige Achsen sind ein späterer
   Montageschritt; der Controller wird ebenfalls später montiert. Diese
   Anleitung legt weder Schienenpositionen noch deren Ausrichtung fest.

Die Profile, Verbindungen und Schraubenpositionen sind in der
[Explosionszeichnung](images/assembly-frame.svg) schematisch dargestellt.
