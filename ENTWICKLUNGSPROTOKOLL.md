
# Entwicklungsprotokoll – BewegungsLabor

## Projektübersicht

**Projekt:** BewegungsLabor – Drei Bewegungsarten im Weg-Zeit-Diagramm  
**Modul:** Projekt Applikation, PHSG, HS26  
**Fachbereich:** Natur und Technik, NaTech 7  
**Zielgruppe:** Sekundarstufe I  
**Programmiersprache:** Python  
**Grafikbibliothek:** py5  
**Entwicklungsumgebung:** PyCharm  
**Versionsverwaltung:** Git und GitHub  

## Zweck dieses Dokuments

Dieses Entwicklungsprotokoll dokumentiert die wesentlichen
Entwicklungsschritte, technischen Entscheidungen, fachlichen
Grundlagen, Schwierigkeiten und Testergebnisse.

Es dient der Nachvollziehbarkeit des Entwicklungsprozesses
sowie als Grundlage für die spätere systematische Erarbeitung
des Programmierverständnisses und die Vorbereitung auf das
mündliche Fachgespräch.

Die ausführliche Erklärung des Programmcodes erfolgt nach
Fertigstellung der Applikation anhand der finalen Programmversion.

Die KI-Nutzung wird separat in KI_Deklaration.md dokumentiert.


---

# Schritt 1 – Entwicklungsumgebung einrichten

## Entwicklungsziel

Eine funktionsfähige lokale Entwicklungsumgebung für die
Programmierung einer interaktiven grafischen Python-Applikation
einrichten und die Versionsverwaltung vorbereiten.

## Technische Umgebung

- Betriebssystem: macOS
- PyCharm: 2025.2.3
- Python: 3.14.0
- Java: 19.0.1
- py5: 0.10.12a0
- Virtuelle Umgebung: .venv
- Lokaler Projektordner: PythonProject2

## Umgesetzte Arbeiten

- Virtuelle Python-Umgebung eingerichtet.
- py5 und erforderliche Java-Umgebung eingerichtet.
- Grafisches Testprogramm erstellt und erfolgreich ausgeführt.
- Git und GitHub eingerichtet.
- .gitignore eingerichtet.

## Technische Entscheidungen

Die Grafikbibliothek py5 ermöglicht die Erstellung der
Benutzeroberfläche, der Bewegungsanimation und der Diagramme
innerhalb eines gemeinsamen Programmfensters.

Die virtuelle Umgebung trennt die projektspezifischen
Python-Abhängigkeiten von anderen Python-Projekten.

Git ermöglicht eine nachvollziehbare Versionierung des Codes.
GitHub dient der Sicherung und Bereitstellung des Projekts.

## Später zu erarbeitende Konzepte

- Python-Interpreter
- Virtuelle Umgebung
- Bibliotheken und Abhängigkeiten
- Zusammenspiel von Python, py5 und Java
- Git-Repository
- Commit und Push
- Funktion von .gitignore

## Testing und Status

- Grafischer py5-Systemtest erfolgreich.
- Entwicklungsumgebung funktionsfähig.
- Git und GitHub eingerichtet.

Status: abgeschlossen.


---

# Schritt 2 – Physikalisches Bewegungsmodell

## Entwicklungsziel

Ein von der grafischen Darstellung unabhängiges,
fachlich korrektes und wiederverwendbares physikalisches
Bewegungsmodell entwickeln.

## Betroffene Dateien

- motion.py
- test_motion.py

## Ursprüngliche Versuchsbedingungen

Alle drei Bewegungsarten starten bei 0 m und legen innerhalb
von 10 Sekunden insgesamt 50 Meter zurück.

### Gleichförmige Bewegung

- Anfangsgeschwindigkeit: 5 m/s
- Beschleunigung: 0 m/s²

### Gleichmässig beschleunigte Bewegung

- Anfangsgeschwindigkeit: 0 m/s
- Beschleunigung: +1 m/s²

### Gleichmässig verzögerte Bewegung

- Anfangsgeschwindigkeit: 10 m/s
- Beschleunigung: -1 m/s²

Die Durchschnittsgeschwindigkeit beträgt jeweils 5 m/s.

## Fachliche Grundlagen

Allgemeine Weg-Zeit-Gleichung:

s(t) = v0 * t + 0.5 * a * t²

Allgemeine Geschwindigkeits-Zeit-Gleichung:

v(t) = v0 + a * t

Bei negativer Beschleunigung wird ein möglicher Stillstand
berücksichtigt. Negative Geschwindigkeiten und Richtungswechsel
sind im vorgesehenen Modell nicht enthalten.

## Zentrale Konstanten und Datenstrukturen

- SIMULATION_DURATION
- TRACK_LENGTH
- START_POSITION
- MOTIONS

Das Dictionary MOTIONS enthält die drei Bewegungsarten
mit Namen, Anfangsgeschwindigkeit und Beschleunigung.

## Implementierte Funktionen

### effective_time(t, v0, a)

Begrenzt negative Zeitwerte auf null und berücksichtigt
bei negativer Beschleunigung den Stillstandszeitpunkt.
Negative Anfangsgeschwindigkeiten werden abgelehnt.

### distance(t, v0, a)

Berechnet den zurückgelegten Weg in Metern.

### velocity(t, v0, a)

Berechnet die momentane Geschwindigkeit in Metern pro Sekunde.

## Technische Entscheidungen

Die drei Bewegungsarten verwenden dieselben parametrisierten
Berechnungsfunktionen.

Dadurch wird die physikalische Logik nicht für jede
Bewegungsart separat implementiert (DRY-Prinzip).

Die Begrenzung auf die jeweilige Versuchsdauer erfolgt
später in der Programmsteuerung und nicht in den
allgemeinen physikalischen Berechnungsfunktionen.

## Später zu erarbeitende Konzepte

- Konstanten und Variablen
- Funktionsparameter
- Rückgabewerte
- Dictionaries und verschachtelte Dictionaries
- Bedingungen
- Eingabevalidierung
- ValueError
- Parametrisierung
- DRY-Prinzip
- Automatisierte Unit-Tests

## Testing und Status

- Acht automatisierte Testmethoden erfolgreich.
- Manuelle Funktionskontrollen erfolgreich.
- Git-Commit erstellt und auf GitHub hochgeladen.

Commit-Nachricht:

Implement physics motion model and automated tests

Status: abgeschlossen.


---

# Schritt 3 – Grafisches Grundlayout und Modellerweiterung

## Entwicklungsziel

Eine hochwertige, übersichtliche und für den Unterricht
geeignete grafische Benutzeroberfläche entwickeln.

Zusätzlich wurde der ursprüngliche Funktionsumfang
zugunsten eines stärker experimentell ausgerichteten
BewegungsLabors erweitert.

## 3.1 – Änderung der Projektkonzeption

Die ursprünglich festen Bewegungsparameter schränkten
die experimentellen Möglichkeiten der Applikation ein.

Deshalb wurde entschieden, zwei physikalische Grössen
durch die Benutzer einstellbar zu machen:

- Durchschnittsgeschwindigkeit: 2–8 m/s
- Versuchsdauer: 5–15 s
- Schrittweite: jeweils 1

Der Gesamtweg ergibt sich automatisch aus den Einstellungen:

Gesamtweg = Durchschnittsgeschwindigkeit * Versuchsdauer

Die Standardwerte von 5 m/s und 10 Sekunden bleiben erhalten.

## Didaktische Begründung

Die Schülerinnen und Schüler sollen nicht nur drei
Bewegungsarten beobachten, sondern auch selbstständig
Versuchsbedingungen verändern, Vermutungen überprüfen
und physikalische Zusammenhänge untersuchen können.

Bei identischen Einstellungen legen alle drei
Bewegungsarten weiterhin denselben Gesamtweg in
derselben Zeit zurück.

Dadurch bleibt die unmittelbare Vergleichbarkeit der
unterschiedlichen Bewegungsverläufe erhalten.

## 3.2 – Erweiterung des physikalischen Modells

### Betroffene Datei

motion.py

### Neue Funktion

create_motions(average_speed, duration)

Die Funktion erzeugt ein neues Dictionary mit den
Bewegungsparametern für alle drei Bewegungsarten.

### Physikalische Grundlagen

T = gesamte Versuchsdauer
v_avg = Durchschnittsgeschwindigkeit

Gleichförmige Bewegung:

- v0 = v_avg
- a = 0

Gleichmässig beschleunigte Bewegung:

- v0 = 0
- a = 2 * v_avg / T

Gleichmässig verzögerte Bewegung:

- v0 = 2 * v_avg
- a = -2 * v_avg / T

Alle drei Bewegungsarten erreichen denselben Gesamtweg.

Zur Hälfte der Versuchsdauer besitzen alle drei
Bewegungsarten dieselbe momentane Geschwindigkeit,
aber unterschiedlich grosse zurückgelegte Wege.

### Technische Entscheidungen

- Die bisherigen Berechnungsfunktionen bleiben unverändert.
- MOTIONS bleibt als Standardkonfiguration erhalten.
- Neue Bewegungsparameter werden in einem neuen Dictionary
  erzeugt.
- Die Standardkonfiguration wird nicht überschrieben.
- Ungültige, nicht endliche und nicht positive Eingabewerte
  werden abgelehnt.
- Die vorgesehenen Wertebereiche werden später durch die
  Benutzeroberfläche begrenzt.

### Später zu erarbeitende Konzepte

- Dynamische Erzeugung von Dictionaries
- Funktionsparameter und Rückgabewerte
- Eingabevalidierung
- Python-Standardbibliothek math
- isfinite()
- Unveränderte Standardkonfiguration
- Wiederverwendung bestehender Funktionen

## 3.3 – Erweiterung der automatisierten Tests

### Betroffene Datei

test_motion.py

### Neue Testklasse

TestVariableMotions

### Neue Testmethoden

- test_standard_parameters
- test_all_parameter_combinations
- test_invalid_average_speed
- test_invalid_duration
- test_independent_motion_parameters

### Testumfang

77 unterschiedliche Kombinationen aus
Durchschnittsgeschwindigkeit und Versuchsdauer.

Bei drei Bewegungsarten ergeben sich insgesamt
231 überprüfte Bewegungsszenarien.

Überprüft werden unter anderem:

- Übereinstimmung mit dem ursprünglichen Modell
- Anfangs- und Endgeschwindigkeiten
- Beschleunigungen
- Zurückgelegte Gesamtwege
- Wege und Geschwindigkeiten zur Versuchsmitte
- Ungültige Eingabewerte
- Unabhängigkeit erzeugter Bewegungsparameter

### Später zu erarbeitende Konzepte

- unittest.TestCase
- Testmethoden
- Verschachtelte Schleifen
- range()
- Dictionary-Iteration mit items()
- subTest()
- assertEqual()
- assertAlmostEqual()
- assertRaises()
- Gleitkommazahlen und Rundungsabweichungen

## 3.4 – Grafisches Grundlayout

### Betroffene Datei

visualization.py

### Umgesetzte Gestaltung

- Fenstergrösse: 1200 × 680 Pixel
- Heller Hintergrund
- Einheitliche serifenlose Typografie
- Zentrale Farb- und Layoutkonstanten
- Zweispaltiges Layout
- Grosser Diagrammbereich
- Horizontale Bewegungsstrecke
- Variable Zielmarkierung
- Vorbereitete Bewegungsauswahl
- Platzhalter für zwei Schieberegler
- Platzhalter für Simulationssteuerung
- Anzeige physikalischer Anfangswerte
- Vorbereiteter Vergleichsbereich

### Farbzuordnung

- Gleichförmig: Blau (#1D4ED8)
- Beschleunigt: Petrolgrün (#0F766E)
- Verzögert: Bernstein (#B45309)

Die Farben werden später bei der Bewegungsauswahl,
dem Bewegungsobjekt und den Graphen konsistent verwendet.

### Feste Darstellungsskalen

- Bewegungsstrecke: 0–120 m
- Zeitachse: 0–15 s
- Wegachse: 0–120 m
- Vorgesehene Geschwindigkeitsachse: 0–20 m/s

Die festen Skalen gewährleisten die visuelle Vergleichbarkeit
unterschiedlicher Versuchsbedingungen.

### Zentrale grafische Funktionen

Initialisierung:

- setup_visualization()

Wiederverwendbare Zeichenfunktionen:

- draw_text()
- draw_line()
- draw_circle()
- draw_box()
- draw_panel()
- draw_button()
- format_value()

Koordinatenumrechnung:

- track_x()
- plot_x()
- plot_y()

Darstellungsbereiche:

- draw_header()
- draw_track()
- draw_diagram()
- draw_motion_selection()
- draw_slider()
- draw_settings()
- draw_controls()
- draw_measurements()
- draw_comparison()

Gesamtdarstellung:

- draw_layout()

### Technische Entscheidungen

Die grafische Darstellung wird in einzelne Funktionen
unterteilt. Wiederkehrende Gestaltungselemente werden
durch gemeinsame Hilfsfunktionen erzeugt.

Physikalische Grössen werden in Bildschirmkoordinaten
umgerechnet. Die vertikale Diagrammkoordinate muss
aufgrund des Bildschirmkoordinatensystems invertiert werden.

Die grafische Datei berechnet keine eigenständigen
physikalischen Bewegungsmodelle.

Ein früherer statischer Layoutentwurf wurde durch
die erweiterte, parametrisierte Version ersetzt.

### Später zu erarbeitende Konzepte

- Bildschirmkoordinatensystem
- Pixelkoordinaten
- Lineare Skalierung
- Umrechnung physikalischer Grössen
- RGB- und Hexadezimalfarben
- Layoutkonstanten
- Tupel
- Listen
- Schleifen und enumerate()
- Optionale Funktionsparameter
- Standardargumente
- Grafische Hilfsfunktionen
- Schriftinitialisierung
- Formatierung von Zahlen und f-Strings

## 3.5 – Anbindung der Programmsteuerung

### Betroffene Datei

main.py

Die Programmsteuerung verbindet das physikalische Modell
mit der grafischen Darstellung.

### Implementierte Bestandteile

- Import von py5
- Import von motion
- Import von visualization als vis
- Initialisierung der Standardparameter
- Erzeugung der aktuellen Bewegungsparameter
- Auswahl der gleichförmigen Bewegung als Standard
- Initialisierung der vergangenen Zeit mit 0.0
- Berechnung von Weg und momentaner Geschwindigkeit
- Übergabe der Werte an die grafische Darstellung

### Zentrale Funktionen

- settings()
- setup()
- draw()

Der Programmstart erfolgt über py5.run_sketch().

Die Bildwiederholrate wurde vorläufig auf 30 FPS festgelegt.

### Später zu erarbeitende Konzepte

- Modulimporte
- Importalias
- Zusammenspiel mehrerer Programmdateien
- Globale Variablen
- py5-Programmablauf
- Wiederholte Ausführung von draw()
- Übergabe berechneter Daten zwischen Funktionen
- if __name__ == "__main__"

## 3.6 – Technische Schwierigkeiten und Lösungen

### Problem 1 – Programmstart in PyCharm

Bei einer früheren Kontrolle erschien beim Start über
die Run-Funktion von PyCharm kein sichtbares Fenster.

Der Start über das Terminal funktionierte.

Verwendeter Startbefehl:

python main.py

Die genaue Ursache des ursprünglichen Startproblems
wurde nicht abschliessend geklärt.

### Problem 2 – Graues Programmfenster

Nach der Überarbeitung von visualization.py erschien
zunächst nur ein graues Fenster.

Die Terminal-Ausgabe zeigte einen AttributeError.

Ursache:

Die tatsächlich gespeicherte main.py verwendete noch
die veraltete Funktion vis.init_fonts().

Die neue Schnittstelle lautet vis.setup_visualization().

Ausserdem benötigte die neue Funktion draw_layout()
mehrere Übergabeparameter.

Lösung:

- Fehlerausgabe im Terminal analysiert.
- Tatsächlich gespeicherten Code mit cat main.py überprüft.
- main.py vollständig durch die aktualisierte Version ersetzt.
- Speicherung und Funktionsaufrufe mit grep kontrolliert.
- Programm erfolgreich erneut gestartet.

Die macOS-Warnung zum Secure Coding war nicht die
Ursache des Fehlers.

### Problem 3 – GitHub-Authentifizierung

Beim direkten Git-Push über das Terminal erschien
zuvor eine Authentifizierungsabfrage.

Der Push über die Git-Funktion von PyCharm funktionierte.

Deshalb wird für den Upload weiterhin die bereits
funktionierende PyCharm-Menüfunktion verwendet.

## 3.7 – Testing und Qualitätskontrolle

Erfolgreich überprüft:

- Syntax aller vier Python-Dateien
- Alle 13 automatisierten Testmethoden
- Programmstart unter macOS
- Vollständige grafische Darstellung
- Korrekte physikalische Anfangswerte
- Zielmarkierung bei 50 m
- Feste Strecken- und Diagrammskalen
- Lesbarkeit am Laptop
- Abstände und visuelle Hierarchie

Testbefehle:

python -m py_compile main.py motion.py visualization.py test_motion.py

python -m unittest -v test_motion

Testergebnis:

Ran 13 tests
OK

Die physikalischen Tests überprüfen das Bewegungsmodell,
nicht die spätere grafische Interaktion.

Die visuelle Kontrolle erfolgte anhand eines tatsächlichen
Screenshots des ausgeführten Programms.

Datum der abschliessenden Layoutkontrolle: 09.12.2026

## 3.8 – Abgrenzung des aktuellen Funktionsumfangs

### Implementiert und erfolgreich überprüft

- Parametrisiertes physikalisches Bewegungsmodell
- Automatisierte physikalische Tests
- Grafisches Grundlayout
- Zusammenspiel der drei Programmdateien im Anfangszustand
- Korrekte Anzeige der Standardwerte
- Umrechnung in grafische Koordinaten
- Variable Zielmarkierung als vorbereitete Funktion

### Grafisch vorbereitet, aber noch nicht funktionsfähig

- Bewegungsauswahl
- Schieberegler für Durchschnittsgeschwindigkeit
- Schieberegler für Versuchsdauer
- Start und Reset
- Vergleichsschaltfläche
- Umschaltung der Diagrammart

### Noch zu implementieren

- Bewegungsanimation
- Dynamisches Weg-Zeit-Diagramm
- Zeitmessung während eines Versuchs
- Start, Pause, Weiter und Reset
- Automatisches Versuchsende
- Aktive Mausinteraktionen
- Dynamische Live-Messwerte
- Speicherung abgeschlossener Versuche
- Verwaltung der Versuchsreihen
- Vergleichsmodus
- Vollständige Zustandskontrolle

Das Geschwindigkeit-Zeit-Diagramm bleibt eine optionale
Erweiterung, abhängig vom verfügbaren Arbeitsbudget.

## 3.9 – Geplante Zustands- und Vergleichslogik

Diese Festlegungen sind konzeptionell und noch nicht
implementiert:

- Versuchseinstellungen während laufender oder pausierter
  Versuche sperren.
- Abgeschlossene Bewegungsarten unter denselben
  Versuchsbedingungen speichern.
- Vergleich ab zwei unterschiedlichen abgeschlossenen
  Bewegungsarten ermöglichen.
- Parameteränderungen starten eine neue Versuchsreihe.
- Reset setzt den aktuellen Versuch zurück, ohne die
  abgeschlossenen Vergleichsversuche zu löschen.

## 3.10 – Hinweise für den späteren Feinschliff

- Zielmarkierung gegebenenfalls mit konkreter Distanz
  beschriften.
- Aktuellen Simulationszustand deutlich anzeigen.
- Kontrast des Diagrammrasters bei Projektion überprüfen.
- Vergleichszähler und Legende selbsterklärend gestalten.
- Koordinaten späterer interaktiver Bedienelemente zentral
  definieren.
- Lesbarkeit bei maximalen Messwerten überprüfen.
- Tatsächliche Lesbarkeit bei einer Unterrichtsprojektion
  überprüfen.

## 3.11 – Versionierung

Vorgesehene Commit-Nachricht:

Implement configurable motion model and graphical base layout

Commit und GitHub-Upload sind zum Zeitpunkt dieses
Eintrags noch ausstehend.

Status: Implementierung und Kontrollen abgeschlossen.
Dokumentation und Versionierung in Arbeit.


---

# Aktuelle Softwarearchitektur

## main.py

Zentrale Programmsteuerung und Verbindung zwischen
physikalischem Modell und grafischer Darstellung.

## motion.py

Physikalische Konstanten, Bewegungsparameter und
wiederverwendbare Berechnungsfunktionen.

## visualization.py

Grafische Darstellung, Layout, Zeichenfunktionen,
Koordinatenumrechnung und Bedienelemente.

## test_motion.py

Automatisierte Überprüfung des physikalischen Modells.

## README.md

Projektbeschreibung, Installation, Programmstart und
Bedienung der fertigen Applikation.

## KI_Deklaration.md

Separate Dokumentation der KI-Nutzung.

## ENTWICKLUNGSPROTOKOLL.md

Entwicklungsentscheidungen, technische Herausforderungen,
Testergebnisse und Grundlagen der späteren Lernphase.


---

# Weitere Entwicklungsschritte

4. Bewegungsanimation
5. Dynamisches Weg-Zeit-Diagramm
6. Simulationssteuerung
7. Bewegungsauswahl und Parametersteuerung
8. Vergleichsmodus
9. Testing und Feinschliff
10. Dokumentation und Abschluss

Nach Fertigstellung beginnt die separate Phase der
Erarbeitung des Programmierverständnisses anhand
des vollständigen finalen Programmcodes.

