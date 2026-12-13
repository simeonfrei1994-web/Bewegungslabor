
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

# Schritt 0 – Projektfindung und konzeptionelle Abgrenzung

## Ursprüngliche Idee und Weiterentwicklung

Die ursprüngliche Projektidee war der Vergleich zweier gleichförmiger Bewegungen auf parallelen Strecken mit individuell einstellbaren Geschwindigkeiten. Im gemeinsamen Weg-Zeit-Diagramm sollten Einholen und Überholen untersucht werden.

Nach dem rückblickenden Bericht des Studierenden vom 13.12.2026 wies der Dozent im Teams-Chat auf ein ähnliches Vorhaben einer anderen Gruppe hin. In der zweiten Modulveranstaltung (der ersten vom Studierenden besuchten Veranstaltung) wurde dies mündlich besprochen. Der Studierende schlug selbst vor, statt zweier Bewegungsobjekte drei Bewegungsarten miteinander zu vergleichen. Der Dozent stimmte mündlich zu; auch Mitstudierende reagierten positiv.

Der hochgeladene Originalchat zur Projektfindung belegt die Auswahl der ursprünglichen Variante 2 und den Auftrag des Studierenden, das Projekt wegen der Ähnlichkeit mit dem anderen Vorhaben auf gleichförmige, beschleunigte und verzögerte Bewegungen auszurichten. ChatGPT unterstützte die Ausarbeitung dieses Vorschlags.

## Fachliche und technische Begründung

- Inhaltliche Eigenständigkeit gegenüber dem anderen Projekt (Schnittpunkt zweier linearer Weg-Zeit-Graphen).
- Untersuchung konstanter, zunehmender und abnehmender Geschwindigkeit anhand der Graphsteigung.
- Ein einzelnes animiertes Objekt und ein gemeinsames parametrisiertes Bewegungsmodell reduzieren die technische und visuelle Komplexität.
- Gespeicherte Versuche ermöglichen einen direkten Vergleich der Graphformen.

## Formeller Stand der Projekteingabe

Die ursprüngliche Projektidee liegt als PDF vor. Nach Angaben des Studierenden wurde nach der mündlichen Zustimmung keine separate verbindliche schriftliche Projekteingabe via Formular eingereicht, da er die mündliche Vereinbarung als ausreichend verstand. Die LNW-Unterlagen (S. 4–5) sehen jedoch eine verbindliche Formulareingabe nach dem Go und einen begründeten Abänderungsantrag bei Änderungen vor. Eine ausdrückliche Befreiung von der schriftlichen Eingabe oder ein formeller Abänderungsantrag sind nicht belegt. Die mündliche inhaltliche Zustimmung wird deshalb nicht als formelle schriftliche Genehmigung ausgegeben.

Quellen: «Ursprüngliche Projektidee 2.pdf», Originalchat zur Projektideenfindung («Eingefügter Text(7).txt»), rückblickende Angaben des Studierenden vom 13.12.2026 und offizielle LNW-Unterlagen. Der damalige Teams-Kommentar des Dozenten liegt hier nicht als Original vor; die mündliche Besprechung ist als Erinnerung des Studierenden dokumentiert.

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

Commit-Nachricht:

Implement configurable motion model and graphical base layout

Nachtrag zu Schritt 3: Commit, GitHub-Push und Kontrolle des
Repository-Inhalts wurden gemäss Übergabeprompt zu Schritt 4
erfolgreich abgeschlossen.

Status: abgeschlossen.


---

# Schritt 4 – Bewegungsanimation

## Entwicklungsziel

Zeitbasierte, flüssige und physikalisch korrekte Animation eines
Bewegungsobjekts mit synchroner Anzeige von Zeit, Weg und
momentaner Geschwindigkeit für alle drei Bewegungsarten.

Planbudget: 45 Minuten (keine tatsächlich erfasste Arbeitszeit).

## 4.1 – Zeitbasierte Animation

Betroffene Programmdatei: main.py.

Neu implementiert:

- Import von monotonic aus der Python-Standardbibliothek time.
- Zustandsvariable start_time mit Anfangswert None.
- Funktion update_simulation_time().
- Aufruf der Zeitaktualisierung am Anfang von draw().
- Begrenzung der Objektposition auf den Gesamtweg und exakte
  Zuweisung des Zielwerts am Versuchsende.

Die erste Ausführung von draw() setzt den Startzeitpunkt und
beginnt bei 0 Sekunden. Die vergangene Zeit wird als Differenz
zwischen aktueller monotoner Zeit und Startzeitpunkt bestimmt.
Die Simulation verwendet nicht die Anzahl gezeichneter Bilder
als Zeitmass. Die tatsächliche Bildwiederholrate bestimmt damit
nur die Häufigkeit der grafischen Aktualisierung, nicht die
physikalische Simulationszeit.

Die Zeit wird mit min() auf die Versuchsdauer begrenzt. Nach
Erreichen der Dauer wird sie nicht weiter aktualisiert. Der
zurückgelegte Weg wird am Zielpunkt exakt auf den Gesamtweg
gesetzt, um kleine Gleitkommaabweichungen zu vermeiden.

Weg und Geschwindigkeit werden weiterhin mit distance() und
velocity() aus motion.py berechnet und zusammen mit derselben
Simulationszeit an vis.draw_layout() übergeben. Die bestehende
Funktion track_x() bildet die Position auf die Strecke ab.
Die Dateien motion.py, visualization.py und test_motion.py
bleiben in Schritt 4 unverändert.

## Technische Entscheidungen

- Gemeinsame Animationslogik für alle drei Bewegungsarten.
- Monotone Zeitquelle statt bildbasierter Zeitfortschreibung.
- Zeitbegrenzung in main.py, nicht im Bewegungsmodell.
- Physikalische Endgeschwindigkeit bleibt sichtbar; sie wird
  bei gleichförmiger und beschleunigter Bewegung nicht künstlich
  auf null gesetzt.
- Vorläufiger einmaliger automatischer Start beim ersten Bild.
  Die reguläre Steuerung folgt in Schritt 6.
- Feste Strecken- und Diagrammskalen sowie Farbzuordnung bleiben
  erhalten. Keine zusätzlichen Dateien oder Fremdbibliotheken.

## 4.2 – Funktionskontrolle aller drei Bewegungsarten

Die Bewegungsauswahl wurde vorübergehend in main.py geändert.
Nach jeder Änderung wurde das Programm über das PyCharm-Terminal
neu gestartet. Die Standardkonfiguration wurde wiederhergestellt.

Referenzwerte bei 5 m/s Durchschnittsgeschwindigkeit und 10 s
Versuchsdauer (Weg / momentane Geschwindigkeit):

| Bewegungsart | t = 0 s | t = 5 s | t = 10 s |
|---|---|---|---|
| Gleichförmig | 0 m / 5 m/s | 25 m / 5 m/s | 50 m / 5 m/s |
| Beschleunigt | 0 m / 0 m/s | 12,5 m / 5 m/s | 50 m / 10 m/s |
| Verzögert | 0 m / 10 m/s | 37,5 m / 5 m/s | 50 m / 0 m/s |

Alle drei grafischen Bewegungsabläufe wurden vom Studierenden
als erfolgreich bestätigt. Die Werte der Tabelle sind die
mathematischen Sollwerte; es wurden keine separaten
instrumentellen Messprotokolle der Zwischenzeiten erstellt.

## 4.3 – Variable Versuchsbedingungen und Grenzfälle

Zusätzliche grafische Tests durch vorübergehende Änderungen der
Versuchseinstellungen in main.py:

| Test | Bewegungsart | Durchschnitt | Dauer | Gesamtweg | Endgeschwindigkeit |
|---|---|---:|---:|---:|---:|
| A – Minimum | Gleichförmig | 2 m/s | 5 s | 10 m | 2 m/s |
| B – Maximum | Beschleunigt | 8 m/s | 15 s | 120 m | 16 m/s |
| C – Nicht ganzzahlige Beschleunigung | Verzögert | 7 m/s | 9 s | 63 m | 0 m/s |

Alle 19 Checklistenpunkte (einschliesslich Wiederherstellung der
Standardkonfiguration) wurden vom Studierenden als erfolgreich
bestätigt. Überprüft wurden unter anderem variable Zielmarkierung,
korrekte Endwerte, Bewegungsverlauf, Lesbarkeit bei Maximalwerten
und Vermeidung eines Überschiessens bzw. einer Rückwärtsbewegung.

## 4.4 – Abschliessende Tests und Qualitätskontrolle

Vom Studierenden bestätigte Ergebnisse:

- 8 Funktionskontrollen in Teilschritt 4.1 erfolgreich.
- Grafische Kontrolle aller drei Bewegungsarten in 4.2 erfolgreich.
- 19 Checklistenpunkte in 4.3 erfolgreich.
- Syntaxkontrolle aller vier Python-Dateien erfolgreich.
- Alle 13 bestehenden automatisierten Testmethoden bestanden.
- 8 abschliessende Checklistenpunkte in 4.4 erfolgreich.
- Standardkonfiguration wiederhergestellt: 5 m/s, 10 s, uniform.
- Keine neuen grafischen oder funktionalen Fehler festgestellt.

Testbefehle:

```bash
python -m py_compile main.py motion.py visualization.py test_motion.py
python -m unittest -v test_motion
python main.py
```

Die bestehenden automatisierten Tests prüfen weiterhin das
physikalische Modell (einschliesslich 231 parametrisierter
Bewegungsszenarien). Die grafische Animation wurde lokal manuell
geprüft. Keine neuen persistenten automatisierten Animationstests
wurden hinzugefügt. Eine quantitative Messung der tatsächlichen
Bildwiederholrate oder Zeitgenauigkeit wurde nicht durchgeführt.
Die lokale aktuelle main.py wurde nach den Änderungen nicht erneut
als Datei an die KI übermittelt; der Stand ist durch die
Bestätigungen des Studierenden dokumentiert.

## Später zu erarbeitende Konzepte

- Python-Standardbibliothek time und monotonic().
- Monotone Zeit gegenüber Systemuhr und Bildwiederholrate.
- None als noch nicht initialisierter Startzeitpunkt.
- Globale Zustandsvariablen, global und Zuweisungen.
- Früher Funktionsabbruch mit return.
- min(), Begrenzung der Simulationszeit und Endbedingungen.
- Gleitkommaabweichungen und exakte Zielposition.
- Wiederholte Ausführung von draw() und synchrone Übergabe
  physikalischer Messwerte an die grafische Darstellung.
- Unterschied zwischen automatisierten Modelltests und manuellen
  grafischen Funktionskontrollen.

## Abgrenzung des Funktionsumfangs

Implementiert und erfolgreich manuell überprüft: Bewegungsanimation,
Zeitmessung, laufende Messwerte und automatisches Versuchsende.

Weiterhin geplant: dynamischer Graph (Schritt 5), interaktive
Simulationssteuerung (Schritt 6), Bewegungsauswahl und Schieberegler
(Schritt 7), Versuchsreihen und Vergleichsmodus (Schritt 8).
Die Kopfzeile und die sichtbaren Bedienelemente bleiben vorerst
unverändert; der Hinweis auf die noch inaktive Bedienung ist weiterhin
zutreffend, auch wenn die Bezeichnung Layoutvorschau die Animation
noch nicht berücksichtigt.

## 4.5 – Dokumentation und Versionierung

Die KI-Deklaration wird um die tatsächlich verwendeten Prompts,
KI-generierten Programmteile und Quellen ergänzt.

Für diesen Entwicklungsstand vorgesehener Commit:

`Implement time-based motion animation`

Technische Implementierung und lokale Kontrollen: abgeschlossen.

Git-Commit: 48440e6
Commit-Nachricht: Implement time-based motion animation

Die erfolgreiche Versionierung wurde am 12.12.2026 anhand
von git status und git log bestätigt. Der lokale Branch main
und der zuletzt bekannte Remote-Branch origin/main stimmen
überein.

Status: abgeschlossen.

---

# Schritt 5 – Dynamisches Weg-Zeit-Diagramm

## Entwicklungsziel

Entwicklung eines dynamischen Weg-Zeit-Diagramms, dessen
Graph synchron zur Bewegung des Objekts und zur Anzeige
der aktuellen physikalischen Messwerte entsteht.

Der Graph soll den tatsächlich zurückgelegten Weg aller drei
Bewegungsarten fachlich korrekt, flüssig und übersichtlich
darstellen.

Planbudget: 60 Minuten (keine tatsächlich erfasste Arbeitszeit).

## 5.1 – Berechnung der Graphpunkte

### Betroffene Datei

main.py

### Neue Konstante

GRAPH_SAMPLES_PER_SECOND = 20

Die Konstante legt die zeitliche Auflösung des Graphen
auf 20 Abtastpunkte pro Sekunde fest.

Der zeitliche Abstand zwischen zwei regulären Graphpunkten
beträgt somit 0,05 Sekunden.

### Neue Funktion

create_graph_points(elapsed, position, v0, a)

Die Funktion erzeugt eine Liste von Weg-Zeit-Punkten
vom Versuchsbeginn bis zur aktuellen Simulationszeit.

Jeder Graphpunkt besteht aus einem Tupel mit zwei Werten:

- Zeit in Sekunden
- Zurückgelegter Weg in Metern

Die Graphpunktliste beginnt im Koordinatenursprung.

Bei einer Simulationszeit von null enthält die Liste
ausschliesslich den Startpunkt.

Weitere Graphpunkte werden mithilfe einer while-Schleife
in festen zeitlichen Abständen erzeugt.

Die physikalischen Wegwerte werden ausschliesslich durch
die bestehende Funktion motion.distance() berechnet.

Der letzte Graphpunkt wird separat mit der tatsächlichen
Simulationszeit und der bereits berechneten aktuellen
Objektposition ergänzt.

Dadurch stimmen die aktuelle Kurvenspitze und die
physikalischen Werte des Bewegungsobjekts exakt überein.

Doppelte Zeitpunkte am Ende der Liste werden durch
die strikte Schleifenbedingung vermieden.

Bei der maximalen Versuchsdauer von 15 Sekunden
entstehen höchstens 301 Graphpunkte.

### Technische Entscheidungen

- Feste zeitliche Abtastung statt Speicherung einzelner
  Animationsbilder.
- Verwendung eines ganzzahligen Abtastindex.
- Keine fortlaufende Addition des Zeitintervalls,
  wodurch kumulative Rundungsabweichungen vermieden werden.
- Neuerzeugung der Graphpunktliste bei jedem Aufruf
  der Darstellungsfunktion draw().
- Unabhängigkeit der Graphpunktberechnung von der
  tatsächlichen Bildwiederholrate.
- Keine zusätzliche physikalische Berechnungsformel.
- Keine zusätzliche Zeitquelle.
- Keine neuen Programmdateien oder Fremdbibliotheken.

Die Funktion ist unabhängig von der konkreten Bewegungsart
und kann später auch für abgeschlossene Vergleichsversuche
verwendet werden.

## 5.2 – Grafische Darstellung des Graphen

### Betroffene Datei

visualization.py

### Neue Funktion

draw_graph(motion_key, graph_points)

Die Funktion erhält die Bewegungsart und eine vorbereitete
Liste von Graphpunkten.

Aufeinanderfolgende Punkte werden durch Liniensegmente
miteinander verbunden.

Für die Umrechnung physikalischer Werte in Bildschirm-
koordinaten werden die bestehenden Funktionen plot_x()
und plot_y() verwendet.

Die bereits vorhandenen Hilfsfunktionen draw_line()
und draw_circle() übernehmen die grafische Darstellung.

Der letzte Graphpunkt wird durch einen ausgefüllten Kreis
hervorgehoben.

Eine leere Graphpunktliste wird durch einen vorzeitigen
Funktionsabbruch behandelt.

Eine Liste mit nur einem Punkt führt ausschliesslich zur
Darstellung dieses Punkts.

### Angepasste Funktion

draw_diagram(motion_key, graph_points)

Die Funktion erhält neu die vorbereiteten Graphpunkte.

Der bisherige statische Startpunkt wurde durch den Aufruf
von draw_graph() ersetzt.

### Gestalterische Entscheidungen

- Linienbreite des Graphen: 3 Pixel.
- Durchmesser des aktuellen Endpunkts: 9 Pixel.
- Gleichförmige Bewegung: Blau (#1D4ED8).
- Beschleunigte Bewegung: Petrolgrün (#0F766E).
- Verzögerte Bewegung: Bernstein (#B45309).
- Unveränderte Zeitachse von 0 bis 15 Sekunden.
- Unveränderte Wegachse von 0 bis 120 Metern.
- Bestehende Rasterlinien und Achsenbeschriftungen
  bleiben erhalten.

Die Farbzuordnung stimmt mit derjenigen des
Bewegungsobjekts und der Bewegungsauswahl überein.

Die grafische Darstellung enthält weiterhin keine
eigenständige physikalische Bewegungsberechnung.

## 5.3 – Synchronisation von Animation und Diagramm

### Betroffene Dateien

- main.py
- visualization.py

### Angepasste Funktion in main.py

draw()

Nach der Aktualisierung der Simulationszeit und der
Berechnung der physikalischen Messwerte wird die Funktion
create_graph_points() aufgerufen.

Die erzeugte Graphpunktliste wird zusammen mit den
bisherigen physikalischen Werten an draw_layout()
übergeben.

### Angepasste Funktion in visualization.py

draw_layout(motion_key, average_speed, duration,
            elapsed, position, speed, total_distance,
            graph_points)

Die Schnittstelle wurde um den Parameter graph_points
erweitert.

draw_layout() übergibt die Graphpunkte an draw_diagram().
Diese Funktion ruft wiederum draw_graph() auf.

### Datenfluss

1. update_simulation_time() aktualisiert die Simulationszeit.
2. motion.distance() berechnet den aktuellen Weg.
3. motion.velocity() berechnet die momentane Geschwindigkeit.
4. create_graph_points() erzeugt die Graphpunktliste.
5. draw_layout() erhält alle benötigten Darstellungswerte.
6. draw_diagram() und draw_graph() zeichnen den Graphen.

Bewegungsobjekt, Messwerte und Graph verwenden dieselbe
Simulationszeit und dieselbe physikalische Berechnungsgrundlage.

Es wird kein zukünftiger Bewegungsverlauf vorausgezeichnet.

Am Versuchsende bleiben Objektposition, Messwerte und
vollständiger Graph unverändert sichtbar.

Der einmalige automatische Start bleibt vorläufig erhalten.
Die reguläre Simulationssteuerung folgt in Schritt 6.

### Weitere Anpassung

Der Entwicklungsstatus in der Kopfzeile wurde aktualisiert:

Animation und Graph aktiv - Bedienung noch inaktiv

## 5.4 – Fachliche und technische Funktionskontrollen

### Mathematische Referenzwerte unter Standardbedingungen

Durchschnittsgeschwindigkeit: 5 m/s
Versuchsdauer: 10 s
Gesamtweg: 50 m

| Zeit | Gleichförmig | Beschleunigt | Verzögert |
|---|---:|---:|---:|
| 0 s | 0 m | 0 m | 0 m |
| 2 s | 10 m | 2 m | 18 m |
| 5 s | 25 m | 12,5 m | 37,5 m |
| 8 s | 40 m | 32 m | 48 m |
| 10 s | 50 m | 50 m | 50 m |

Die Tabellenwerte sind mathematische Sollwerte.
Es wurden keine separaten instrumentellen Messprotokolle
für die Zwischenzeitpunkte erstellt.

### Fachliche Eigenschaften der Graphen

Gleichförmige Bewegung:

- Linearer Weg-Zeit-Graph.
- Konstante positive Steigung.
- Konstante Geschwindigkeit.

Gleichmässig beschleunigte Bewegung:

- Nach oben gekrümmter parabelförmiger Graph.
- Zunehmende Steigung.
- Zunehmende Geschwindigkeit.

Gleichmässig verzögerte Bewegung:

- Nach unten gekrümmter parabelförmiger Graph.
- Abnehmende, nicht negative Steigung.
- Horizontale Tangente am Versuchsende.
- Keine Rückwärtsbewegung.

Die Steigung des Weg-Zeit-Graphen entspricht der
momentanen Geschwindigkeit.

### Manuelle grafische Funktionskontrollen

Vom Studierenden bestätigte Ergebnisse:

- Teilschritt 5.1 B: alle vier Kontrollpunkte erfüllt,
  einschliesslich der Sicherung der Dokumentation
  aus Schritt 4.
- Teilschritt 5.1 C: alle sieben Kontrollpunkte erfüllt.
- Teilschritt 5.2: alle zehn Kontrollpunkte erfüllt.
- Teilschritt 5.3: alle 13 Kontrollpunkte erfüllt.

Die drei Standardbewegungen wurden im Rahmen von 5.3
und 5.4 A zur grafischen Überprüfung vorgesehen.

Die gleichförmige Standardbewegung sowie die Endwerte
und das unveränderte Stehenbleiben der verzögerten
Standardbewegung wurden ausdrücklich bestätigt.

Für die vollständige Checkliste von 5.4 A liegt keine
gesonderte ausdrückliche Bestätigung aller 19 Punkte vor.

### Zusätzliche Tests unter variablen Versuchsbedingungen

| Test | Bewegungsart | Durchschnitt | Dauer | Gesamtweg | Endgeschwindigkeit |
|---|---|---:|---:|---:|---:|
| A | Gleichförmig | 2 m/s | 5 s | 10 m | 2 m/s |
| B | Beschleunigt | 8 m/s | 15 s | 120 m | 16 m/s |
| C | Verzögert | 7 m/s | 9 s | 63 m | 0 m/s |

Bestätigte Ergebnisse nach Behebung des Fehlers in Test A:

- Test A: alle sieben Kontrollpunkte erfüllt.
- Test B: alle neun Kontrollpunkte erfüllt.
- Test C: alle zehn Kontrollpunkte erfüllt.
- Nachkontrolle und Wiederherstellung der
  Standardkonfiguration: alle sieben Kontrollpunkte erfüllt.

Überprüft wurden insbesondere Kurvenform, Farbzuordnung,
Synchronität, korrekte Endwerte, Lesbarkeit und das
unveränderte Stehenbleiben nach Versuchsende.

### Automatisierte Modelltests

Alle 13 bestehenden automatisierten Testmethoden
in test_motion.py wurden erfolgreich ausgeführt.

Die Tests umfassen weiterhin die 77 vorgesehenen
Parameterkombinationen mit insgesamt 231
Bewegungsszenarien.

Die Dateien motion.py und test_motion.py wurden
in diesem Entwicklungsschritt nicht verändert.

### Zusätzliche automatisierte Graphpunktprüfung

Die neue Funktion create_graph_points() wurde durch einen
einmaligen automatisierten Terminaltest systematisch geprüft.

Testumfang:

- 7 unterschiedliche Durchschnittsgeschwindigkeiten.
- 11 unterschiedliche Versuchsdauern.
- 3 Bewegungsarten.
- 11 Prüfzeitpunkte pro Bewegungsszenario.

Gesamtumfang:

7 * 11 * 3 * 11 = 2541 Prüfdurchläufe

Überprüfte Eigenschaften:

- Korrekter Startpunkt.
- Exakter aktueller Endpunkt.
- Höchstens 301 Graphpunkte.
- Genau ein Punkt bei Simulationszeit null.
- Korrekte Anzahl der Punkte am Versuchsende.
- Feste zeitliche Abtastung von 0,05 Sekunden.
- Streng ansteigende Zeitkoordinaten.
- Keine doppelten Zeitpunkte.
- Keine Vorauszeichnung zukünftiger Wegwerte.
- Monotoner Wegverlauf innerhalb numerischer Toleranzen.
- Übereinstimmung mit unabhängigen mathematischen
  Referenzwerten.

Bestätigtes Testergebnis:

2541 von 2541 Prüfdurchläufen bestanden.

Für diese Prüfung wurde keine zusätzliche permanente
Testdatei angelegt.

Der Test überprüft die Graphpunktberechnung, nicht die
grafische Darstellung, die tatsächliche Bildwiederholrate
oder die instrumentell gemessene Zeitgenauigkeit.

### Abschliessende technische Kontrollen

Verwendete Befehle:

python -m py_compile main.py motion.py visualization.py test_motion.py

python -m unittest -v test_motion

git status -sb

git diff --check

Alle sechs abschliessenden Kontrollpunkte wurden
vom Studierenden als erfolgreich bestätigt.

Die Standardkonfiguration wurde wiederhergestellt:

- Durchschnittsgeschwindigkeit: 5 m/s.
- Versuchsdauer: 10 s.
- Bewegungsart: uniform.

## Technische Schwierigkeiten und Lösungen

### Problem 1 – Fehlende Bewegung bei minimalen Versuchsparametern

Bei der grafischen Überprüfung von Test A war keine
Bewegung sichtbar.

Zur Fehlerdiagnose wurde der tatsächlich gespeicherte
Programmcode mit folgendem Befehl überprüft:

cat main.py

Dabei wurde festgestellt, dass die Konstante
GRAPH_SAMPLES_PER_SECOND fehlte.

Die Konstante war vermutlich beim Ersetzen des
Abschnitts mit den Versuchseinstellungen versehentlich
entfernt worden. Die vorherige Änderungsanleitung
grenzte den zu ersetzenden Abschnitt nicht ausreichend
eindeutig ab.

Ohne diese Konstante kann die Graphpunktberechnung
bei positiver Simulationszeit nicht ausgeführt werden.

Lösung:

- Fehlende Konstante erneut eingefügt.
- Datei gespeichert.
- Programm erneut gestartet.
- Alle sieben Kontrollpunkte von Test A erfolgreich
  überprüft.

Bei den nachfolgenden Tests wurden ausschliesslich
die drei eigentlichen Versuchseinstellungen verändert.

### Problem 2 – Formatierungshinweis bei Git

Bei der abschliessenden Kontrolle mit git diff --check
erschien folgende Meldung:

visualization.py:783: new blank line at EOF.

Ursache war eine zusätzliche Leerzeile am Dateiende.

Die überflüssige Leerzeile wurde entfernt.
Der abschliessende einfache Zeilenumbruch blieb erhalten.

Die erneute Git-Kontrolle verlief erfolgreich.

Es handelte sich um einen Formatierungshinweis und
nicht um einen funktionalen Programmfehler.

## Später zu erarbeitende Konzepte

- Zeitliche Abtastung kontinuierlicher Bewegungsverläufe.
- Konstanten zur zentralen Parametrisierung.
- Listen als geordnete Datensammlungen.
- Tupel als Koordinatenpaare.
- Leere und einpunktige Listen.
- append() zum Ergänzen von Listenelementen.
- while-Schleifen und Schleifenbedingungen.
- Ganzzahlige Abtastindizes.
- Vergleichsoperatoren < und <=.
- Zugriff auf Listenelemente über Indizes.
- Negative Indizes und Zugriff mit [-1].
- len() und range().
- Entpacken von Tupeln.
- Vorzeitiger Funktionsabbruch mit return.
- Liniensegmente als grafische Kurvenapproximation.
- Umrechnung physikalischer Werte in Pixelkoordinaten.
- Zusammenhang zwischen Weg-Zeit-Graph und Geschwindigkeit.
- Synchronisation mehrerer Darstellungsbereiche.
- Erweiterung bestehender Funktionsschnittstellen.
- Übergabe von Listen zwischen Funktionen und Modulen.
- Gleitkommazahlen und numerische Toleranzen.
- assert-Anweisungen und math.isclose().
- Systematische Prüfung kombinierter Eingabeparameter.
- Unterschied zwischen mathematischen Modelltests,
  Graphpunktprüfungen und visuellen Funktionskontrollen.
- Fehlerdiagnose anhand tatsächlich gespeicherter Dateien.
- Git-Differenzen und Formatierungskontrollen.

## Abgrenzung des Funktionsumfangs

### Implementiert und überprüft

- Zeitbasierte Bewegungsanimation.
- Dynamisches Weg-Zeit-Diagramm.
- Parametrisierte Graphpunktberechnung.
- Synchrone Darstellung von Bewegungsobjekt,
  Graph und aktuellen Messwerten.
- Einheitliche Farbzuordnung.
- Hervorhebung der aktuellen Kurvenspitze.
- Automatisches Versuchsende.
- Unveränderte Darstellung nach Versuchsende.

### Weiterhin geplant

- Interaktive Simulationssteuerung mit Start, Pause,
  Weiter und Reset (Schritt 6).
- Aktive Bewegungsauswahl und Schieberegler (Schritt 7).
- Speicherung abgeschlossener Versuche und
  Vergleichsmodus (Schritt 8).

Das Geschwindigkeit-Zeit-Diagramm bleibt eine optionale
Erweiterung bei ausreichendem Arbeitsbudget.

## 5.5 – Dokumentation und Versionierung

Abschliessende technische Funktionskontrollen:
12.12.2026.

Die KI-Nutzung wird separat in KI_Deklaration.md
dokumentiert.

Vorgesehener Git-Commit:

Implement synchronized distance-time graph

Technische Implementierung und Funktionskontrollen:
abgeschlossen.

Nachtrag vom 12.12.2026: Git-Commit, GitHub-Push und
Repository-Kontrolle wurden gemäss dem Übergabeprompt zu Schritt 6
vollständig erfolgreich bestätigt (9/9 Kontrollpunkte).
Commit-Nachricht: `Implement synchronized distance-time graph`.
Die konkrete Commit-ID wurde nicht übermittelt.
Status: abgeschlossen.

---


# Schritt 6 – Interaktive Simulationssteuerung

## Entwicklungsziel

Eine robuste, selbsterklärende Steuerung mit bewusst ausgelöstem
Start, Pause, Weiter, Reset und automatischem Versuchsende entwickeln.
Bewegungsobjekt, Weg-Zeit-Graph und Messwerte verwenden weiterhin
dieselbe Simulationszeit.

Planbudget: 60 Minuten (keine tatsächlich erfasste Arbeitszeit).

Betroffene Dateien: main.py und visualization.py.
motion.py und test_motion.py bleiben unverändert.

## 6.1 – Zustands- und Zeitsteuerung

Neu: zentrale Variable `simulation_state` mit vier Zuständen.
Der bisherige automatische Start wurde entfernt. `elapsed_time` und
`start_time` bleiben die einzigen Zeitvariablen der Steuerung.

| Zustand | Primäre Aktion | Folgezustand | Reset |
|---|---|---|---|
| idle | Start | running | inaktiv |
| running | Pause | paused (bzw. finished bei erreichtem Ende) | idle |
| paused | Weiter | running | idle |
| finished | keine | finished | idle |

Zusätzlich erfolgt running → finished automatisch beim Erreichen
der Versuchsdauer.

Angepasste Funktion: `update_simulation_time()`.
Sie aktualisiert die Zeit ausschliesslich in running, begrenzt sie
mit `min(monotonic() - start_time, duration)` auf die Versuchsdauer
und setzt beim Ende den Zustand finished sowie start_time = None.

Neue Funktion: `toggle_simulation()`.
Beim Start oder Fortsetzen wird `start_time = monotonic() - elapsed_time`
gesetzt. Beim Pausieren wird zuerst die Zeit aktualisiert; der Zustand
paused wird nur gesetzt, wenn der Versuch noch running ist. Dadurch
hat das reguläre Versuchsende Vorrang. Während der Pause bleibt
elapsed_time konstant und start_time ist None.

Neue Funktion: `reset_simulation()`.
Setzt elapsed_time auf 0.0, start_time auf None und simulation_state
auf idle. Bewegungsart, Durchschnittsgeschwindigkeit und Dauer bleiben
erhalten. Die Funktion verändert keine künftigen Vergleichsdaten.
Die Anfangsgeschwindigkeit wird weiterhin aus dem Modell berechnet;
bei einer verzögerten Bewegung ist sie nicht null.

## 6.2 – Grafische Simulationssteuerung

Neue Layoutkonstanten in visualization.py:

- CONTROL_BUTTON_GAP und CONTROL_BUTTON_WIDTH
- PRIMARY_BUTTON und RESET_BUTTON (Tupel: x, y, Breite, Höhe)

Die Positionen und Grössen der bisherigen Schaltflächen bleiben
unverändert. Dieselben Rechtecke dienen der Darstellung und später
der Trefferprüfung, ohne doppelte Koordinatendefinition.

Angepasste Funktionen:

- `draw_button(x, y, w, h, label, enabled=False, primary=False)`:
  aktive primäre Schaltfläche dunkel mit weisser Schrift; aktive
  sekundäre Schaltfläche weiss mit Umrandung; inaktive Schaltflächen
  grau. Bestehende Aufrufe ohne Zusatzargumente bleiben inaktiv.
- `draw_header(simulation_state)`: Status Bereit, Versuch läuft,
  Pausiert oder Versuch abgeschlossen.
- `draw_controls(simulation_state)`: Beschriftung Start, Pause,
  Weiter oder Beendet. Die primäre Schaltfläche ist in finished
  inaktiv, Reset in idle inaktiv.
- `draw_layout(..., graph_points, simulation_state)`: übergibt den
  Zustand an Kopfzeile und Steuerung. Der Aufruf in main.draw()
  wurde gleichzeitig um den neunten Parameter ergänzt.

Die neutrale Farbe der Steuerung wahrt die bestehende Farbzuordnung
zu den Bewegungsarten. Die übrigen Bedienelemente bleiben inaktiv.

## 6.3 – Mausinteraktion

Neue Funktionen in main.py:

- `point_in_bounds(mouse_x, mouse_y, bounds)`: prüft, ob die Position
  innerhalb des rechteckigen Schaltflächenbereichs liegt; linke und
  obere Grenze eingeschlossen, rechte und untere Grenze ausgeschlossen.
- `mouse_pressed()`: verarbeitet ausschliesslich die linke Maustaste,
  liest py5.mouse_x und py5.mouse_y und verwendet die zentralen
  Rechtecke aus visualization.py. Ein if/elif-Zweig verhindert mehrere
  Steuerungsaktionen pro Mausereignis. Bei der primären Schaltfläche
  wird finished, bei Reset idle ausgeschlossen.

Die Zustandsänderungen bleiben in main.py; visualization.py übernimmt
nur die Darstellung und stellt Layoutkoordinaten bereit. Der vorhandene
Graphalgorithmus und die physikalischen Berechnungen bleiben unverändert.

## 6.4 – Funktionskontrollen und Grenzfälle

Die folgenden Ergebnisse wurden vom Studierenden ausdrücklich nach
lokaler Durchführung bestätigt:

| Kontrolle | Ergebnis |
|---|---|
| 6.1 – Zustands- und Zeitsteuerung | 10/10 |
| 6.2 – Grafische Steuerung | 13/13 |
| 6.3 – Bedienungsablauf | 17/17 |
| 6.4 A – Reset und Interaktionsgrenzen | 8/8 |
| 6.4 B – Beschleunigt, minimale Parameter | 7/7 |
| 6.4 C – Verzögert, maximale Parameter | 9/9 |
| 6.4 – Abschliessende Kontrollliste | 10/10 |

Die Abschlussliste bestätigt teilweise bereits aufgeführte Tests;
die Zahlen sind nicht als Anzahl unabhängiger Tests zu addieren.

Manuell geprüfte Versuche (mathematische Sollwerte):

| Bewegungsart | Durchschnitt | Dauer | Gesamtweg | Anfangs-v | End-v |
|---|---:|---:|---:|---:|---:|
| Gleichförmig | 5 m/s | 10 s | 50 m | 5 m/s | 5 m/s |
| Beschleunigt | 2 m/s | 5 s | 10 m | 0 m/s | 4 m/s |
| Verzögert | 8 m/s | 15 s | 120 m | 16 m/s | 0 m/s |

Bestätigt wurden unter anderem Start, wiederholtes Pausieren und
Fortsetzen, unveränderte Darstellungswerte während mehrsekündiger
Pausen, reguläres Versuchsende, Reset aus allen Zuständen, erneuter
Start, Rechtsklicks ohne Wirkung und Klicks ausserhalb der Steuerung.
Die korrekten physikalischen Anfangs- und Endwerte sowie die Lesbarkeit
bei maximalen Parametern wurden ebenfalls bestätigt.

### Automatisierte Zustands- und Zeitprüfung

Ein einmaliger Terminaltest mit unittest.mock.Mock und patch ersetzt
main.monotonic durch eine kontrollierte Zeitquelle und vis.draw_layout
durch ein Mock-Objekt. Die Argumente des tatsächlichen draw()-Aufrufs
werden als Momentaufnahme geprüft.

Alle 77 Parameterkombinationen (7 Geschwindigkeiten × 11 Dauern)
für jede der drei Bewegungsarten wurden durchlaufen: 231 Szenarien.
Der Test prüft insbesondere Zustand und Zeit vor Start, wiederholte
Pause und Fortsetzung, unveränderte Darstellungsargumente während
Pause, Graphendpunkt, Vorrang des Endes vor Pause, automatisches Ende,
Reset aus allen Zuständen sowie unveränderte Versuchseinstellungen.
Alle 231 Szenarien wurden vom Studierenden als bestanden bestätigt.
Keine zusätzliche permanente Testdatei wurde erstellt. Der Testblock
ist im Entwicklungs-Chat und in der KI-Deklaration referenziert.

### Abschliessende technische Prüfung

- Syntaxkontrolle aller vier Python-Dateien: erfolgreich bestätigt.
- Alle 13 bestehenden Modelltests: erfolgreich bestätigt.
- git diff --check: ohne Ausgabe bestätigt.
- Standardkonfiguration: 5 m/s, 10 s, uniform wiederhergestellt.
- GRAPH_SAMPLES_PER_SECOND = 20 und Graphfunktion unverändert.
- Abschliessender grafischer Programmstart und Standardversuch:
  erfolgreich bestätigt.

Die automatisierte Zustandsprüfung ersetzt die grafische Darstellung;
sie ist kein automatisierter GUI-Test. Die lokale Mausinteraktion und
Darstellung wurden manuell geprüft. Es wurden keine instrumentellen
Messungen der Zeitgenauigkeit, Bildrate oder Eingabelatenz durchgeführt.
Die nach Schritt 6 lokal gespeicherten Python-Dateien wurden für die
Dokumentation noch nicht erneut hochgeladen; die Ergebnisse stützen
sich auf die bestätigten Implementierungsanweisungen und lokalen Tests.

## Technische Herausforderungen und Entscheidungen

- Vermeidung der Anrechnung von Pausenzeiten durch Neuberechnung
  der Zeitreferenz beim Fortsetzen.
- Versuchsende hat Vorrang vor einer Pause am zeitlichen Grenzpunkt.
- Einheitliche Zeitbasis für Animation, Graph und Messwerte.
- Reset stellt auch eine positive physikalische Anfangsgeschwindigkeit
  bei verzögerter Bewegung korrekt wieder her.
- Gemeinsame Koordinaten für sichtbare und anklickbare Schaltflächen.
- Gleichzeitige Anpassung von draw_layout()-Definition und Aufruf.
- Keine zusätzlichen Programmdateien, Klassen oder Fremdbibliotheken.
- In Schritt 6 wurden keine weiteren lokalen Fehler gemeldet.

## Später zu erarbeitende Programmierkonzepte

- Zustandsverwaltung, Zeichenketten und erlaubte Zustandsübergänge.
- global, None, if/elif, return und logische Bedingungen.
- Monotone Zeitquelle und rekonstruierte Zeitreferenz nach einer Pause.
- Tupel, Entpacken mit * und optionale Funktionsparameter.
- Dictionaries zur Zuordnung von Status- und Schaltflächentexten.
- Ereignisgesteuerte Programmierung mit mouse_pressed().
- Trefferprüfung anhand von Bildschirmkoordinaten.
- Trennung von Steuerungslogik und grafischer Darstellung.
- Mock, patch, kontrollierte Zeitquelle, assert und Regressionstests.

## Abgrenzung des Funktionsumfangs

Implementiert und erfolgreich lokal geprüft: Start, Pause, Weiter,
Reset, automatische Beendigung, zustandsabhängige Status- und
Schaltflächendarstellung sowie synchrone Aktualisierung der Messwerte,
Animation und des Weg-Zeit-Graphen.

Weiterhin geplant: aktive Bewegungsauswahl und Schieberegler (Schritt 7),
Speicherung abgeschlossener Versuche und Vergleich (Schritt 8).
Das optionale Geschwindigkeit-Zeit-Diagramm ist nicht implementiert.
Die künftige Sperrung der Auswahl und Einstellungen in running und
paused wird in Schritt 7 ergänzt.

## 6.5 – Dokumentation und Versionierung

Datum: 12.12.2026. Technische Implementierung und lokale Tests
abgeschlossen. Dokumentationsfassung zur lokalen Übernahme erstellt.

Vorgesehener Commit:
`Implement interactive simulation controls and state management`

Nachtrag vom 12.12.2026: Git-Commit, GitHub-Push und Repository-Kontrolle
wurden im Übergabeprompt zu Schritt 7 ausdrücklich als erfolgreich
bestätigt (6.5: 10/10 Kontrollpunkte). Die Commit-ID wurde nicht
übermittelt. Status: abgeschlossen.

---

# Schritt 7 – Bewegungsauswahl und Parametersteuerung

## Entwicklungsziel

Die drei Bewegungsarten und die beiden Versuchsparameter werden direkt
in der Benutzeroberfläche bedienbar. Die Einstellungen bleiben während
laufender und pausierter Versuche gesperrt. Fachliche Vergleichbarkeit,
Zeitsteuerung, feste Diagrammskalen und bisherige Architektur bleiben
erhalten. Planbudget: 80 Minuten (keine gemessene Arbeitszeit).

## 7.1 – Interaktive Bewegungsauswahl

Betroffene Dateien: main.py und visualization.py.

- motion_row_bounds(index) liefert gemeinsame Zeichen- und Trefferkoordinaten
  aus SELECTION_PANEL, PADDING und Zeilenindex.
- settings_are_editable() erlaubt Änderungen ausschliesslich in idle und
  finished. select_motion(motion_key) übernimmt einen tatsächlichen Wechsel
  und ruft reset_simulation() auf. Ein Klick auf die bereits ausgewählte
  Bewegungsart verändert weder Versuch noch Graph.
- mouse_pressed() berücksichtigt weiterhin nur linke Mausklicks und
  prüft zusätzlich die Auswahlzeilen anhand derselben Koordinaten.
- draw_motion_selection(selected_motion, enabled) zeigt Auswahlfarbe,
  Hervorhebung und gesperrten Zustand einschliesslich Hinweis «Gesperrt».
- draw_layout() erhält settings_enabled; main.py übergibt den Wert aus
  settings_are_editable(). Die grafische und funktionale Sperre nutzen
  damit dieselbe Zustandsentscheidung.

Ein Bewegungswechsel ändert weder Durchschnittsgeschwindigkeit noch Dauer.
Nach einem tatsächlich geänderten Versuch erscheint die neue Bewegungsart
am Ursprung mit korrektem Anfangswert; kein automatischer Start.

## 7.2 – Interaktive Schieberegler

Betroffene Dateien: main.py und visualization.py.

### Gemeinsame Reglergeometrie und Konfiguration

- SLIDERS enthält je Regler Schlüssel, Beschriftung, vertikalen Offset,
  Minimum, Maximum und Einheit; MIN_SPEED/MAX_SPEED und
  MIN_DURATION/MAX_DURATION bleiben die Grenzen.
- SLIDER_INSET = 10, SLIDER_TRACK_OFFSET = 15, SLIDER_HIT_RADIUS = 10.
- slider_track(slider_key) liefert die beiden horizontalen Endpunkte
  und die Höhe der sichtbaren Bahn. slider_bounds(slider_key) leitet
  daraus den Trefferbereich einschliesslich des Knopfs ab.
- draw_slider(slider_key, value, enabled) und
  draw_settings(average_speed, duration, enabled) zeichnen die Regler
  und erhalten die gemeinsame Aktivierungsinformation aus draw_layout().

### Interaktion und Aktualisierung

- active_slider speichert den gerade gezogenen Regler oder None.
- slider_value(slider_key, mouse_x) bildet die Mausposition linear auf
  den Wertebereich ab, begrenzt den relativen Anteil auf 0 bis 1 und
  rundet mit int(Anteil * Wertebereich + 0.5) auf die nächste Stufe.
- update_slider(slider_key, mouse_x) übergibt den neuen Wert und den
  jeweils unveränderten anderen Parameter an update_trial_settings().
- update_trial_settings(new_average_speed, new_duration) prüft die
  Zustandssperre und tatsächliche Wertänderung, erzeugt mit
  motion.create_motions() neue Bewegungsparameter, aktualisiert die
  Einstellungen und ruft reset_simulation() auf.
- mouse_pressed() beginnt einen Drag nur bei linkem Klick im jeweiligen
  Trefferbereich und erlaubtem Zustand. mouse_dragged() aktualisiert
  ausschliesslich den begonnenen Regler, auch ausserhalb seiner Bahn;
  mouse_released() beendet den Drag. Weitere Press-Aktionen werden
  während eines aktiven Drags ignoriert.

Die Geschwindigkeit ist von 2 bis 8 m/s, die Dauer von 5 bis 15 s in
Ganzzahlschritten veränderbar. Alle drei Bewegungsarten behalten bei
identischen Einstellungen denselben Gesamtweg (Durchschnitt mal Dauer).
Reglerknopf, Messwerte, Zielmarkierung und Graph werden über draw()
aktualisiert. Keine neue Zeitquelle oder physikalische Formel.
Ein unveränderter Wert löst keinen Reset und keine Neuerzeugung des
Bewegungs-Dictionarys aus. Normales Reset erhält beide Einstellungen
und die gewählte Bewegungsart.

## 7.3 – Grafische Zustandskontrolle

Die visuelle Sperre wurde bereits in 7.1 und 7.2 implementiert.
In 7.3 wurde draw_settings() um den rechts angeordneten Hinweis
«Gesperrt» ergänzt. Die gewählte Bewegungsart und numerischen Werte
bleiben lesbar. Auf zusätzliche Hover-Effekte wurde verzichtet.

| Zustand | Auswahl / Regler | Primäre Schaltfläche | Reset |
|---|---|---|---|
| idle | aktiv | Start | inaktiv |
| running | gesperrt | Pause | aktiv |
| paused | gesperrt | Weiter | aktiv |
| finished | aktiv | Beendet (inaktiv) | aktiv |

## 7.4 – Testing und Qualitätskontrolle

### Bestätigte lokale Prüfungen

- 7.1: 12/12 Kontrollpunkte (Auswahl, Farben, Anfangswerte, Sperren,
  unveränderte Auswahl nach Ende, Klickgrenzen und bisherige Steuerung).
- 7.2: 17/17 Kontrollpunkte (beide Regler, Klick/Drag, Ganzzahlwerte,
  Grenzen, Loslassen, Sperren, Modellaktualisierung und Endwerte).
- 7.3: 10/10 Kontrollpunkte (grafische Zustände, Hinweise, Lesbarkeit,
  keine Überlappungen, maximale Messwerte).
- 7.4: 10/10 Kontrollpunkte; Syntaxprüfung aller vier Python-Dateien,
  alle 13 Modelltestmethoden und alle sechs zusätzlichen automatisierten
  Testmethoden bestanden; git diff --check ohne Ausgabe; Git-Status
  kontrolliert; abschliessender Programmneustart erfolgreich.

Manuelle Grenzfälle in 7.4 (Sollwerte, erfolgreiche Durchführung bestätigt):

| Bewegungsart | Durchschnitt | Dauer | Gesamtweg | v am Anfang | v am Ende |
|---|---:|---:|---:|---:|---:|
| Gleichförmig | 2 m/s | 5 s | 10 m | 2 m/s | 2 m/s |
| Beschleunigt | 8 m/s | 15 s | 120 m | 0 m/s | 16 m/s |
| Verzögert | 7 m/s | 9 s | 63 m | 14 m/s | 0 m/s |

Übereinstimmung von Objekt, Graph und Messwerten sowie keine
Rückwärtsbewegung beim dritten Test bestätigt. Standardkonfiguration
wiederhergestellt: uniform, 5 m/s, 10 s, idle.

### Zusätzlicher einmaliger automatisierter Regressionstest

Datei: BewegungsLabor_Test_7_4.py (extern im Download-Ordner, nicht als
zusätzliche permanente Projektdatei vorgesehen). Der Test wurde in
7.4 bereitgestellt; sein tatsächlicher Quelltext liegt im Entwicklungs-Chat vor.
Ausführung aus dem Projektordner:

```bash
python < "$HOME/Downloads/BewegungsLabor_Test_7_4.py"
```

Der Test verwendet unittest, unittest.mock.Mock und patch sowie ein
simuliertes py5-Modul; die kontrollierte Uhr vermeidet echte Wartezeiten.
Er prüft sechs Testmethoden:

- test_01_motion_selection: 36 Kombinationen (vier Zustände, drei
  aktuelle und drei angeklickte Bewegungsarten), Rechtsklick und Grenzen.
- test_02_all_slider_values: alle 18 ganzzahligen Einzelwerte beider
  Regler, Endpunkte, Begrenzung und Erhalt des anderen Parameters.
- test_03_slider_mouse_and_state: beide Regler in allen vier Zuständen,
  unveränderter Wert, Drag über Grenzen, Loslassen und Sperren.
- test_04_all_parameter_combinations: alle 77 Parameterkombinationen,
  Modellneuerzeugung, Reset, unveränderte Werte und Sperren.
- test_05_time_and_graph_regression: 231 Bewegungs- und Zeitszenarien
  (77 × 3); Anfangs-, Mittel- und Endwerte, Start/Pause/Weiter/Reset,
  Vorrang des Versuchsendes, Graphursprung und -endpunkt, höchstens
  301 Punkte, geordnete Zeitpunkte und nicht abnehmender Weg sowie
  Übergabe der korrekten Darstellungsargumente.
- test_06_layout_state_dispatch: Weitergabe der Aktivierungsinformation
  an Auswahl und Regler in allen vier Zuständen mittels Mock.

Der Studierende bestätigte alle sechs Testmethoden mit OK. Die
Checklistenpunkte und automatisierten Szenarien sind nicht als
unabhängige Einzeltests zu addieren. Mock-Tests ersetzen keine echte
GUI-Kontrolle; letztere wurde lokal manuell bestätigt. Keine
instrumentelle Messung von Zeitgenauigkeit, Bildrate oder Eingabelatenz.
Keine neuen lokalen Fehler gemeldet. Die nach 7.3 lokal gespeicherten
Python-Dateien wurden für 7.5 noch nicht neu hochgeladen; Grundlage
sind die in 7.1–7.3 vorgegebenen Änderungen, der tatsächlich vorliegende
Testquelltext und die ausdrücklichen lokalen Testbestätigungen.

## Technische Entscheidungen und Vorbereitung von Schritt 8

- Keine Änderung an motion.py, test_motion.py oder create_graph_points().
- Gemeinsame Treffer- und Zeichenkoordinaten, zentrale Zustandsentscheidung,
  zentrale Parameteraktualisierung, keine unnötigen Neuerzeugungen.
- update_trial_settings() ist die spätere Stelle für den Beginn einer
  neuen Versuchsreihe bei tatsächlicher Parameteränderung. Normaler Reset,
  Bewegungswechsel und unveränderte Parameter sollen Vergleichsdaten
  später erhalten. Noch keine Vergleichsdatenstruktur implementiert.
- Keine neuen Fremdbibliotheken, Klassen im Anwendungscode oder
  permanenten Programmdateien. Testskript bleibt vorerst extern.

## Später zu erarbeitende Programmierkonzepte

- Ereignisfunktionen, Mauskoordinaten, Trefferrechtecke und Grenzen.
- Gemeinsame Geometrie und DRY, verschachtelte Konfigurations-Dictionaries.
- Lineare Interpolation, Normalisierung, Begrenzung mit min/max,
  Ganzzahlrundung mit int und halber Stufe.
- Drag-Zustand, None, globale Variablen, Bedingungen und frühzeitiges return.
- Identitäts- und Wertvergleiche, Vermeidung unnötiger Modellneuerzeugung.
- Zentrale Zustandslogik, Schnittstellenparameter, Regressionstests,
  Mock und patch im Unterschied zu realen GUI-Tests.

## Abgrenzung und Versionierung (7.5)

Implementiert und erfolgreich lokal geprüft: Bewegungsauswahl, beide
Schieberegler, Neuberechnung, Zustands- und Drag-Logik, grafische
Sperren und bisherige Simulationsfunktionen. Geplant: Vergleichsmodus
(Schritt 8), Feinschliff und Abschluss. Das Geschwindigkeit-Zeit-Diagramm
bleibt inaktiv und optional. Die verbindliche Projekteingabe und das
konkrete Checkpoint-Feedback liegen weiterhin nicht vollständig vor;
eine allfällige formelle Anpassung ist noch zu klären.

Datum: 12.12.2026. Dokumentationsfassung zur lokalen Übernahme erstellt.
Vorgesehener Commit:
`Implement motion selection and interactive parameter controls`

Git-Commit, GitHub-Push und Repository-Kontrolle von Schritt 7 sind
noch nicht bestätigt. Status: technisch abgeschlossen; Versionierung
ausstehend.

Nachtrag (Schritt 8.0): Der Studierende bestätigte alle sechs
Versionskontrollen, einschliesslich Commit, GitHub-Push und
Repository-Kontrolle. Schritt 7 ist damit abgeschlossen und versioniert.
Die konkrete Commit-ID von Schritt 7 wurde nicht übermittelt.

---

# Schritt 8 – Vergleichsmodus

## Entwicklungsziel

Abgeschlossene Bewegungsversuche unter identischen Versuchsbedingungen
speichern und ihre vollständigen Weg-Zeit-Graphen gemeinsam darstellen.
Der Vergleich soll die Unterschiede der Bewegungsverläufe sichtbar machen,
obwohl alle Bewegungsarten denselben Gesamtweg in derselben Zeit zurücklegen.

Planbudget: 70 Minuten für Schritt 8, zuzüglich 5 Minuten für die
nachgeholte Versionierung von Schritt 7 (Planwerte, keine Zeiterfassung).
Bearbeitete Programmdateien: main.py und visualization.py.
motion.py und test_motion.py bleiben gemäss den vorgegebenen Änderungen
unverändert. Keine neuen Fremdbibliotheken oder permanenten Programmdateien.

## 8.0 – Versionskontrolle von Schritt 7

Die übermittelte Terminal-Ausgabe zeigte vier geänderte Dateien
(main.py, visualization.py, ENTWICKLUNGSPROTOKOLL.md, KI_Deklaration.md).
HEAD und der lokal bekannte origin/main standen auf Commit 71ce061
(Implement interactive simulation controls and state management, Schritt 6).
git diff --check lieferte keine Ausgabe. Anschliessend bestätigte der
Studierende alle sechs Versionskontrollen für Schritt 7, einschliesslich
Commit, Push über PyCharm und Repository-Kontrolle. Die konkrete neue
Commit-ID wurde nicht übermittelt.

## 8.1 – Speicherung und Verwaltung der Versuchsreihen

### main.py

- completed_trials = {}: Dictionary mit den Bewegungsartschlüsseln
  uniform, accelerated und decelerated; Werte sind vollständige Listen
  von (Zeit, Weg)-Tupeln. Maximal ein Eintrag je Bewegungsart.
- save_completed_trial(): erzeugt mit create_graph_points() eine neue
  vollständige Graphliste bis duration und dem exakten Gesamtweg
  average_speed * duration. Wiederholung ersetzt den bestehenden Eintrag.
- update_simulation_time(): ruft die Speicherung genau beim Übergang von
  running zu finished auf. Auch beim Pause-Klick nach Ablauf der Dauer
  wird dieser Übergang erkannt; keine Speicherung in weiteren finished-Frames.
- update_trial_settings(): löscht das Dictionary mit clear() ausschliesslich
  nach einer tatsächlichen, zulässigen Parameteränderung und erfolgreicher
  Neuberechnung der Bewegungsparameter; danach Reset. Keine Historie alter
  Versuchsreihen und keine Wiederherstellung bei Rückkehr zu alten Werten.
- reset_simulation(), Bewegungswechsel und Pause/Weiter erhalten die bereits
  gespeicherten Graphen. Unvollständige Versuche werden nicht neu gespeichert.

### visualization.py

Der bisher statische Zähler wurde dynamisch (0 / 3 bis 3 / 3).
Zunächst wurde nur completed_count an draw_layout() übergeben; diese
Schnittstelle wurde in 8.3 auf das Dictionary umgestellt.

## 8.2 – Vergleichsschaltfläche und Zustandslogik

- comparison_active = False: unabhängige Darstellungsoption, kein fünfter
  Simulationszustand.
- comparison_is_available(): nutzt settings_are_editable() und verlangt
  mindestens zwei unterschiedliche abgeschlossene Bewegungsarten.
- toggle_comparison(): wechselt bei verfügbarer Funktion den booleschen
  Zustand; verändert keine Zeit, Parameter oder gespeicherten Versuche.
- toggle_simulation() und reset_simulation() deaktivieren den Vergleich.
  Tatsächliche Bewegungs- und Parameteränderungen nutzen den bestehenden Reset.
- mouse_pressed(): prüft COMPARISON_BUTTON und ruft toggle_comparison() auf.
  Reset ist auch in idle bei aktivem Vergleich möglich.
- COMPARISON_BUTTON: gemeinsame Zeichen- und Treffergeometrie.
- draw_controls(), draw_comparison() und draw_layout() wurden an die
  Zustandsinformation angepasst. Die aktive Vergleichsansicht wird durch
  eine dunkle Schaltfläche mit «Einzelansicht» gekennzeichnet.

| Zustand | Vergleich bei mindestens zwei gespeicherten Versuchen |
|---|---|
| idle | verfügbar |
| running | gesperrt |
| paused | gesperrt |
| finished | verfügbar |

Die gemeinsame Graphdarstellung wurde erst in 8.3 angebunden.

## 8.3 – Gemeinsame Graphdarstellung und grafische Bereinigung

Der Studierende entschied ausdrücklich, das optionale
Geschwindigkeit-Zeit-Diagramm nicht umzusetzen. Die Applikation konzentriert
sich auf den ursprünglichen Weg-Zeit-Zusammenhang und dessen Vergleich.
Die Bereinigung wurde von Schritt 9 in Schritt 8 vorgezogen.

- draw() übergibt completed_trials statt completed_count an draw_layout().
  Die Darstellung leitet den Zähler mit len(completed_trials) daraus ab.
- draw_graph(..., show_endpoint=True): parametrisiert die bestehende
  Graphfunktion. In der Einzelansicht bleibt der aktuelle Endpunkt sichtbar;
  Vergleichsgraphen werden mit show_endpoint=False gezeichnet.
- draw_diagram(): gemeinsame feste Achsen; entweder aktueller Einzelgraph
  oder die gespeicherten vollständigen Graphen, nicht beides zugleich.
  Die Iteration folgt MOTION_LABELS und verwendet die konsistenten Farben.
- draw_comparison_legend(): zeigt ausschliesslich gespeicherte Bewegungsarten.
- Überschrift «Weg-Zeit-Diagramm», Entfernung beider Diagramm-Reiter sowie
  der ungenutzten Konstante MAX_VELOCITY.
- Die Skalen 0–15 s und 0–120 m, das einzelne Bewegungsobjekt und die
  momentane Geschwindigkeit als Messwert bleiben erhalten.
- Der Hinweis «Vergleich | Strecke und Messwerte: Einzelversuch» grenzt
  Vergleichsgraphen von aktueller Animation und Messwerten ab.

### Fachliche Referenz

Bei 5 m/s Durchschnittsgeschwindigkeit und 10 s Dauer erreichen alle drei
Kurven (10 s, 50 m). In der Versuchsmitte liegen die Wege bei 25 m
(gleichförmig), 12,5 m (beschleunigt) und 37,5 m (verzögert).
Im Inneren des Zeitintervalls verläuft der verzögerte Graph oben,
der gleichförmige in der Mitte und der beschleunigte unten.

### Grafischer Fehler und Korrektur

Der tatsächlich ausgeführte Screenshot mit drei Vergleichsgraphen zeigte
korrekte Kurven und Messwerte, aber eine Überlappung der orangefarbenen
Markierung mit dem Ende von «Gleichmässig beschleunigt». Ursache waren
feste horizontale Legendenoffsets ohne Berücksichtigung der Schriftbreiten.

Die Funktion draw_comparison_legend() wurde vollständig überarbeitet:

- Ermittlung der vorhandenen Schlüssel in der festen Bewegungsreihenfolge.
- Einstellung derselben Schrift und Schriftgrösse wie beim Zeichnen.
- Ermittlung der Textbreiten mit py5.text_width().
- Berechnung der Eintragsbreiten aus Linienbreite (18 px), Labelabstand
  (6 px) und tatsächlicher Textbreite.
- Berechnung der Gesamtbreite mit 20 px Abstand zwischen Einträgen;
  rechtsbündige Positionierung innerhalb des Diagrammpanels.
- Fortschreibung der x-Koordinate mittels zip(keys, item_widths).

Der Studierende bestätigte danach alle sieben zusätzlichen Kontrollen,
auch die Abstände zur Achsenbeschriftung und zum Panelrand. Die Korrektur
benötigt keine zusätzlichen Bibliotheken. Ein zweiter Screenshot wurde
bis zur Erstellung dieser Dokumentation nicht übermittelt.

## 8.4 – Systematische Tests und Qualitätskontrolle

### Lokal bestätigte Kontrollen

| Teilschritt | Bestätigtes Ergebnis |
|---|---|
| 8.0 | 6/6 Versionskontrollen (Schritt 7) |
| 8.1 | 21/21 Kontrollpunkte |
| 8.2 | 22/22 Kontrollpunkte |
| 8.3 | 25/25 ursprüngliche Punkte nach Korrektur; zusätzlich 7/7 |
| 8.4 | 18/18 Kontrollpunkte |

Syntax aller vier Python-Dateien und alle 13 bestehenden Modelltests
bestanden. Die acht zusätzlichen Regressionstestmethoden bestanden.
git diff --check ohne Ausgabe; abschliessender Programmneustart und
Standardkonfiguration (uniform, 5 m/s, 10 s, idle, 0 / 3) bestätigt.

Grafisch überprüfte Grenzfallreihen:

| Durchschnitt | Dauer | Gesamtweg | Endgeschwindigkeiten (gleichförmig / beschleunigt / verzögert) |
|---|---|---|---|
| 2 m/s | 5 s | 10 m | 2 / 4 / 0 m/s |
| 8 m/s | 15 s | 120 m | 8 / 16 / 0 m/s |
| 7 m/s | 9 s | 63 m | 7 / 14 / 0 m/s |

Die Werte sind mathematische Sollwerte; die visuellen Funktionskontrollen
wurden durch den Studierenden bestätigt, nicht instrumentell vermessen.

### Externer Regressionstest

Datei: BewegungsLabor_Test_8_4.py, ausserhalb des Projektordners im
Download-Ordner. unittest, unittest.mock.Mock und patch simulieren py5,
Mausdaten und die monotone Zeitquelle. Das Skript importiert die lokalen
Projektdateien und verändert deren Quellcode nicht.

| Testmethode | Prüfschwerpunkt |
|---|---|
| test_01_completion_only_and_replacement | Speicherung nur bei Abschluss, Ersatz, keine wiederholte Speicherung |
| test_02_pause_resume_and_end_priority | Pause, Weiter und Vorrang des regulären Endes |
| test_03_series_lifecycle | Erhalt und Löschen der Versuchsreihe, Zustandsregeln |
| test_04_availability_matrix | 16 Kombinationen aus vier Zuständen und vier Zählerständen |
| test_05_all_saved_graphs | 77 Parameterkombinationen, 231 gespeicherte Graphen; Ursprung, Endpunkt, Abtastung, analytische Werte und Reihenfolge |
| test_06_mouse_and_layout_dispatch | Simulierte Mausinteraktion, Zustände und Datenübergabe |
| test_07_diagram_and_endpoint | Einzel-/Vergleichsansicht, Graphaufrufe und Endpunktmarkierung |
| test_08_legend_geometry | Alle Zweierkombinationen und Dreiervergleich; simulierte Textbreiten, Farben und Abstände |

Ausführung im Projektordner:

```bash
python -m py_compile main.py motion.py visualization.py test_motion.py
python -m unittest -v test_motion
python ~/Downloads/BewegungsLabor_Test_8_4.py
git diff --check
python main.py
```

Am 13.12.2026 wurde die im KI-Arbeitsbereich vorhandene rekonstruierte
Fassung erneut geprüft: Syntax aller vier Dateien, 13 Modelltestmethoden
und 8 Regressionstestmethoden erfolgreich. Die lokalen Ergebnisse sind
separat durch den Studierenden bestätigt. Die nach 8.3 gespeicherten
Original-Python-Dateien wurden noch nicht erneut übermittelt; die
Rekonstruktion ist deshalb nicht als bytegleiche Endfassung zu verstehen.
Mock-Tests prüfen keine echte Schriftmetrik, Projektion oder Eingabelatenz.
Keine instrumentelle Messung von Bildrate oder Zeitgenauigkeit und kein
bestätigter Unterrichts- oder Projektionstest. Checklistenpunkte und
parametrisierte Szenarien werden nicht als unabhängige Einzeltests addiert.

## Technische Entscheidungen und prüfungsrelevante Konzepte

- Dictionary mit beschränktem Umfang statt komplexer Versuchsobjekte;
  Listen von Tupeln, Schlüsselerzeugung, Ersetzung, clear(), len(), in.
- Zeitpunkt der Speicherung an einem eindeutigen Zustandsübergang;
  kein Seiteneffekt der wiederholten grafischen Darstellung.
- Trennung von Simulationszustand und boolescher Darstellungsoption;
  zentrale Sperrlogik und Wiederverwendung bestehender Reset-Funktionen.
- Neue Liste pro Speicherung; Graphpunktberechnung und physikalisches
  Modell bleiben gemeinsam genutzt (DRY).
- Parametrisierung von Zeichenfunktionen, Standardargumente, Schnittstellen
  und Übergabe des Dictionaries zwischen main.py und visualization.py.
- Dynamische Geometrie, Textbreiten, Listenkomprehension, sum(), zip(),
  rechtsbündige Ausrichtung und konsistente Farbzuordnung.
- Regressionstests, kontrollierte Zeitquelle, Mock, patch, Subtests und
  analytische Sollwerte; Abgrenzung von realen GUI-Tests.

## 8.5 – Abgrenzung, Dokumentation und Versionierung

Technisch implementiert und lokal erfolgreich geprüft: alle vorgesehenen
Kernfunktionen einschliesslich Vergleichsmodus. Das optionale zweite
Diagramm ist bewusst nicht Bestandteil des finalen Funktionsumfangs.
Die konkrete verbindliche Projekteingabe und das Checkpoint-Feedback
liegen weiterhin nicht vollständig vor. Eine gegebenenfalls notwendige
formelle Anpassung ist anhand der tatsächlichen Unterlagen zu klären.

Geplant: Gesamtregression, Feinschliff und Reproduzierbarkeitsprüfung in
Schritt 9; README, Abgabeunterlagen und finale Dokumentation in Schritt 10.
Das externe Testskript bleibt vorläufig ausserhalb des Projektordners;
seine dauerhafte Ablage bzw. Aufnahme in die Abgabe ist noch zu entscheiden.

Vorgesehener Commit:
`Implement completed trial comparison and streamline diagram layout`

Stand dieser Fassung: Dokumentation zur lokalen Übernahme erstellt;
Commit, Push und Repository-Kontrolle für Schritt 8 noch ausstehend.

---

# Schritt 9 – Testing und abschliessender Feinschliff

Datum: 13.12.2026. Planbudget: 60 Minuten (keine gemessene Arbeitszeit).

## Entwicklungsziel

Die bereits funktionsfähige Applikation abschliessend fachlich, technisch,
visuell und didaktisch absichern. Keine Erweiterung des Funktionsumfangs.
Die dauerhafte Reproduzierbarkeit der Tests sicherstellen.

## 9.1 – Versionskontrolle und Ist-Stand

Zu Beginn zeigten die lokal übermittelten Git-Ausgaben den Commit
`97bb47b` (Implement motion selection and interactive parameter controls)
als HEAD und origin/main. main.py, visualization.py und beide
Dokumentationsdateien waren geändert; git diff --check war ohne Ausgabe.

Der Studierende bestätigte anschliessend alle sechs Abschlusskontrollen:
Übernahme beider Dokumente, Commit, Push über PyCharm, Kontrolle auf
GitHub und sauberer synchronisierter Git-Status. Schritt 8 ist damit
vollständig versioniert. Commit-Nachricht:
`Implement completed trial comparison and streamline diagram layout`.
Die neue Commit-ID wurde nicht übermittelt.

## 9.2 – Code- und Architekturprüfung

Grundlage: die zu Beginn von Schritt 9 hochgeladenen vier Original-
Python-Dateien. Prüfung der Modellgleichungen, Zeit- und Zustandslogik,
Graphberechnung, Speicher- und Vergleichslogik, Trefferbereiche und
Schnittstellen. Kein grundlegender Architekturumbau erforderlich.

In motion.py wurden die ungenutzten Konstanten TRACK_LENGTH (50 m aus
dem ursprünglichen Festwertmodell) und START_POSITION entfernt. Der
Kommentar zu SIMULATION_DURATION wurde präzisiert; die Standarddauer
und sämtliche physikalischen Funktionen blieben unverändert.

Bewusst beibehalten: drei Anwendungsdateien, globale Zustandsvariablen,
parametrisierte Funktionen, feste Darstellungsskalen, vorhandene
Graphpunktberechnung und dynamische Legendengeometrie. Keine komplexere
Klassenarchitektur oder Leistungsoptimierung ohne konkreten Bedarf.

Der Studierende bestätigte alle neun Kontrollpunkte einschliesslich
Syntax, 13 Modelltests, Programmstart, vollständigem Standardversuch
(10 s, 50 m, 5 m/s, Zähler 1/3) und Git-Diff-Kontrolle.

## 9.3 – Visuelle und didaktische Qualitätskontrolle

Sechs tatsächliche macOS-Screenshots vom 13.12.2026 dokumentieren den
Startzustand, pausierten und abgeschlossenen Standardversuch sowie
Vergleiche bei Standard-, Minimal- und Maximalparametern. Geprüft wurden
visuelle Hierarchie, Ausrichtung, Lesbarkeit, Farbzuordnung, Zielmarkierung,
Diagrammachsen, Graphformen, Legende, Bedienelemente und Messwerte.

- Standard: 5 m/s, 10 s, 50 m. Der pausierte Screenshot zeigt 5,1 s,
  25,3 m und 5,0 m/s (einzeln gerundete Messwerte).
- Minimum: 2 m/s, 5 s, 10 m. Die drei Graphen bleiben erkennbar,
  liegen aufgrund der bewusst festen Skalen eng beieinander.
- Maximum: 8 m/s, 15 s, 120 m. Die Graphen nutzen den gesamten
  Diagrammbereich. Der Screenshot zeigt die verzögerte Bewegung mit
  0,0 m/s Endgeschwindigkeit, nicht die beschleunigte mit 16,0 m/s.
- Die dynamische Legende weist in den gezeigten Vergleichen keine
  sichtbaren Überlappungen auf. Im Standardvergleich ist der aktuelle
  Einzelversuch im Zustand idle; die gespeicherten Graphen bleiben sichtbar.

Die grafische Gesamtgestaltung wurde beibehalten. Verbesserungspotenzial
bestand bei der Verständlichkeit des deaktivierten Vergleichsbuttons.
Die KI schlug zunächst dynamische Hinweise für null bzw. einen gespeicherten
Versuch vor. Diese erste Fassung wurde in 9.4 weiter korrigiert.

## 9.4 – Gesamtregression und Testreproduzierbarkeit

### Endgültige Vergleichsbeschriftung

Bei der Prüfung der zunächst vorgeschlagenen Beschriftung wurde ein
Randfall identifiziert: Während eines laufenden oder pausierten Versuchs
mit mindestens zwei gespeicherten Bewegungsarten hätte die erste Fassung
fälschlich «Noch 1 Versuch» angezeigt.

Die endgültige Funktion draw_comparison() in visualization.py verwendet:

| Bedingung (in dieser Prüf-Reihenfolge) | Beschriftung |
|---|---|
| Vergleich aktiv | Einzelansicht |
| Vergleich verfügbar | Graphen vergleichen |
| 0 gespeicherte Arten | 2 Bewegungsarten nötig |
| 1 gespeicherte Art | Noch 1 andere Art |
| Sonst (mind. 2 Arten, laufend oder pausiert) | Vergleich gesperrt |

Die Verfügbarkeit wird unverändert von main.py bestimmt. Die Beschriftung
verdeutlicht, dass unterschiedliche Arten vollständig durchzuführen sind.
Keine Änderung der Speicher-, Zustands- oder Vergleichslogik.

### Eigene gestalterische Entscheidung des Studierenden

Anhand eines weiteren tatsächlichen Screenshots der Versuchseinstellungen
entschied der Studierende, die kleinen Grenzwertbeschriftungen unter
beiden Schiebereglern (2 und 8; 5 und 15) zu entfernen. Die aktuelle
Einstellung bleibt rechts mit Einheit sichtbar. Ziel: weniger visuelle
Unruhe und keine Nähe bzw. Überlagerung mit dem Reglerknopf.

Die KI gab die exakte Löschanweisung für die beiden draw_text()-Aufrufe
unter «Beschriftung der Grenzwerte» in draw_slider(). Die Reglergeometrie,
Wertebereiche, Schrittweiten und Trefferbereiche blieben unverändert.
Der Studierende bestätigte die sechs zusätzlichen Kontrollpunkte.

### Dauerhafte Regressionstests

Neue Datei: test_simulation.py (unittest, unittest.mock und weitere
Python-Standardbibliotheksmodule). Keine zusätzliche Fremdbibliothek.
Die bisherigen externen Testskripte aus 7.4 und 8.4 lagen der KI nicht als
Originaldateien vor. Die neue Datei wurde anhand der dokumentierten
Prüfbereiche und der aktuellen Anwendungsdateien neu entwickelt; sie ist
keine wörtliche Zusammenführung der alten Skripte.

| Testmethode | Prüfschwerpunkt |
|---|---|
| test_time_and_completion | Zeit, Pause, Weiter, Abschlussvorrang, einmalige Speicherung |
| test_series_lifecycle | Abbruch, Wiederholung, Reset, Vergleich, neue Versuchsreihe |
| test_availability_and_comparison_labels | 16 Zustands-/Zählerkombinationen, Beschriftungen und Steuerung |
| test_all_saved_graphs | 231 vollständige Graphen, analytische Sollwerte |
| test_partial_graph_and_coordinates | Abtastung, Endpunkt, Koordinatenumrechnung |
| test_mouse_and_sliders | Maus, Reglerstufen, Drag-Grenzen, Sperrungen |
| test_draw_dispatch_and_measurements | Messwerte und Datenübergabe an Darstellung |
| test_diagram_and_legend | Einzel-/Vergleichsgraphen, Endpunkte und Legendengeometrie |

Die Tests laden separate Modulinstanzen mit simuliertem py5 und
kontrollierter Zeitquelle. Reproduzierbare Ausführung ohne GUI und ohne
reale Wartezeiten. test_motion.py bleibt unverändert.

### Bestätigte lokale Tests

Der Studierende bestätigte am Ende von 9.4 sämtliche zuvor vorgegebenen
Kontrollpunkte einschliesslich der acht Abschlusskontrollen, 18 grafischen
Kontrollpunkte und sechs zusätzlichen Kontrollen der Reglerbereinigung.
Alle 21 automatisierten Testmethoden (13 Modelltests, 8 Regressionstests)
bestanden laut ausdrücklicher lokaler Bestätigung. Geprüft wurden auch der
erneute Programmstart, die vollständige Standard-Versuchsreihe, die
Vergleichsbeschriftung während einer Wiederholung, Pause und Weiter sowie
der Maximalversuch mit beschleunigter Bewegung (15 s, 120 m, 16 m/s).
Die Standardkonfiguration wurde wieder eingestellt; git diff --check
wurde ohne Ausgabe bestätigt.

Befehle:

```bash
python -m py_compile main.py motion.py visualization.py test_motion.py test_simulation.py
python -m unittest discover -v
python main.py
git diff --check
```

### Erneute KI-Kontrolle bei der Dokumentation (9.5)

Am 13.12.2026 wurden temporäre Kopien der vier zu Beginn hochgeladenen
Originaldateien mit der tatsächlich bereitgestellten test_simulation.py
und den beschriebenen Änderungen aus 9.2–9.4 geprüft. Python 3.13.5:
Syntax aller fünf Dateien erfolgreich; Ran 21 tests in 0.149s, OK.
Die beiden ursprünglichen Dokumente und Python-Uploads wurden dabei
nicht verändert. Dies ist eine rekonstruierte Endfassung, kein Nachweis
der Bytegleichheit mit dem lokalen Projekt. Die Tests simulieren py5 und
Schriftbreiten; sie ersetzen keine tatsächliche macOS-GUI-Prüfung.

77 Parameterkombinationen, 231 Bewegungsszenarien, 231 Graphen und 16
Zustandskombinationen sind Prüfumfänge innerhalb der Testmethoden und
keine zusätzlich zu 21 zu addierenden unabhängigen Tests.

### Grenzen und verbleibende Punkte

Keine instrumentelle Messung von Bildrate, Latenz oder Zeitgenauigkeit;
kein bestätigter realer Unterrichts- oder Beamer-Test. Die didaktische
und visuelle Beurteilung stützt sich auf Code, Screenshots und lokale
Funktionskontrollen. Die Screenshots wurden vor der finalen
Beschriftungsänderung bzw. Reglerbereinigung erstellt; aktuelle Bilder
für die Abgabe sind in Schritt 10 aufzunehmen. Die ursprüngliche
verbindliche Projekteingabe, allfällige Änderungsgenehmigung und konkrete
Checkpoint-Rückmeldungen bleiben anhand realer Unterlagen zu klären.

## Später zu erarbeitende Konzepte

- Bereinigung nicht mehr verwendeter Konstanten; Unterschied zwischen
  Modellparametern, Standardwerten und Darstellungsgrenzen.
- Zustandsabhängige Beschriftung und Reihenfolge von if/elif/else;
  Trennung von Darstellungslogik und tatsächlicher Bedienfreigabe.
- Wiederverwendung einer Zeichenfunktion für beide Regler; Trennung
  von Darstellung, Eingabebereich und physikalischer Berechnung.
- Regressionstest, Testabdeckung, unittest discovery, Mock, patch,
  importlib, isolierte Modulinstanzen und kontrollierte Zeitquelle.
- Analytische Sollwerte, Subtests und Unterschied zwischen Modell-,
  Mock- und realen GUI-Tests.

## 9.5 – Dokumentation und Versionierung

Technische Implementierung und lokale Abschlusskontrollen von 9.1–9.4
bestätigt. Diese Ergänzung und die separate KI-Deklaration wurden zur
Übernahme in PyCharm erstellt. Vorgesehene Commit-Nachricht:
`Finalize usability refinements and add reproducible regression tests`.
Commit, Push und Repository-Kontrolle von Schritt 9 stehen zum Zeitpunkt
dieser Dokumentation noch aus; sie werden erst nach tatsächlicher
Bestätigung als abgeschlossen vermerkt.

Nachtrag vom 13.12.2026: Commit und lokaler Remote-Tracking-Stand
wurden durch die tatsächliche Terminal-Ausgabe bestätigt:

```text
c0c8878 (HEAD -> main, origin/main) Finalize usability refinements and add reproducible regression tests
## main...origin/main
```

Die fünf Python-Dateien des Commits, des lokalen Arbeitsverzeichnisses
und der hochgeladenen Originale stimmen anhand ihrer Git-Blob-IDs
überein. Die abschliessende Kontrolle des GitHub-Repositorys im Browser
ist noch offen (Schritt 10.4).

## 9.6 – Übergabe und Abgrenzung

Die eigentliche Programmierung ist nach den bestätigten Funktionskontrollen
abgeschlossen, sofern keine neuen Fehler auftreten. Schritt 10 dient
README, requirements.txt, vollständiger KI-Deklaration (Schritt 1 noch
anhand Originalchat zu ergänzen), finaler Versionierung, Screenshots,
ZIP-Archiv und Mahara-Abgabe. Die systematische Lernphase folgt getrennt.
Übergabeprompt folgt nach Bestätigung der Versionierung von Schritt 9.

---

# Schritt 10 – Dokumentation und Projektabschluss (Stand 13.12.2026)

## 10.1 – Finaler Ist-Stand

Die lokal bestätigte Umgebung ist Python 3.14.0, Java 19.0.1 und py5 0.10.12a0 unter macOS mit PyCharm 2025.2.3 und aktiver `.venv`. Die Versionen wurden anhand der Terminal-Ausgaben überprüft.

Der letzte bestätigte technische Commit ist `c0c8878` (siehe Nachtrag zu 9.5). Abgleich der Git-Blob-IDs der fünf Python-Originaldateien mit den lokalen Dateien und dem Commit:

| Datei | Git-Blob-ID |
| --- | --- |
| main.py | `9370c8cc9c7b737d2399d576ee28a8a22c35e302` |
| motion.py | `8ab0f3d657eb4e40e35d68a6c300cd692f7319a9` |
| visualization.py | `5222e9fa959d48770e0c04a304c20815e3af80b5` |
| test_motion.py | `951faf4259867cb643f3cc3754b1a1dd49d4e3c7` |
| test_simulation.py | `35e841693ead4edea56aeeebca3cd0a6d65d0bb4` |

Bei der erneuten KI-seitigen Ausführung der unveränderten Originaldateien am 13.12.2026 in einer separaten Umgebung mit Python 3.13.5 waren die Syntaxkontrolle aller fünf Python-Dateien und alle 21 Testmethoden erfolgreich (`Ran 21 tests in 0.150s`, `OK`). Die Regressionstests verwenden simuliertes py5 und eine simulierte Zeitquelle. Dies ist kein zusätzlicher lokaler macOS-GUI-Test. Die zuvor bestätigten lokalen Tests aus Schritt 9 bleiben davon getrennt.

Prüfungstermin gemäss Angaben des Studierenden: 16.12.2026, 10:30 Uhr. Daraus ergibt sich nach der 48-Stunden-Regel (LNW, S. 7) die Abgabefrist 14.12.2026, 10:30 Uhr.

Status: abgeschlossen.

## 10.2 – README und Abhängigkeiten

- README.md mit Projektbeschreibung, didaktischem Nutzen, Bedienung, Architektur, Installations- und Startanleitung, Tests, Grenzen und Quellen erstellt.
- requirements.txt mit `py5==0.10.12a0` erstellt. py5 ist die einzige direkt benötigte externe Python-Bibliothek; transitive Abhängigkeiten werden nicht separat fixiert. Java ist eine separate Voraussetzung.
- Der Studierende bestätigte die Übernahme beider Dateien, die Kontrolle der Markdown-Vorschau, den Inhalt der requirements.txt und den Git-Status ohne Änderungen am bestehenden Programmcode.
- Eine vollständige Neuinstallation in einer frischen Umgebung ist nicht als getestet dokumentiert.

Status: abgeschlossen.

## 10.3 – Prozessreflexion und Dokumentation

### Checkpoint I (04.11.2026)

Nach Angaben des Studierenden vom 13.12.2026 konnte er wegen einer schulinternen Weiterbildung nicht teilnehmen. Er teilte die Abwesenheit dem Dozenten mit und erhielt darauf keine Rückmeldung. Er ging davon aus, dass dies in Ordnung war. Eine ausdrückliche Entschuldigungsgenehmigung oder Dispensation ist nicht belegt. Es liegen keine Rückmeldungen aus diesem Checkpoint vor. Eine Teilnahme, Präsentation oder Diskussion an diesem Termin wird nicht behauptet.

### Checkpoint II (25.11.2026)

Der vorliegende Screenshot des Teams-Beitrags vom 25.11., 12:22 Uhr, trägt den Titel «CHECKPOINT 2: Drei Bewegungsformen» und enthält den GitHub-Link sowie einen Layoutentwurf mit horizontaler Bewegungsstrecke, drei Bewegungsarten, Weg-Zeit-Diagramm, Simulationssteuerung, Live-Messwerten und Vergleichsbereich. Die Beschriftung kennzeichnet ihn als Entwurf mit inaktiver Bedienung. Er belegt die Veröffentlichung des Konzepts, nicht die vollständige Funktionsfähigkeit zu diesem Zeitpunkt.

Nach dem rückblickenden Bericht des Studierenden beurteilten Mitstudierende die Darstellung mündlich positiv: optisch ansprechend, professionell und sinnvoll aufgebaut. Er entschied deshalb, in dieser gestalterischen Richtung weiterzuarbeiten. Eine konkrete Korrekturforderung oder zusätzliche Rückmeldung des Dozenten zum zweiten Checkpoint wurde nicht berichtet.

Einbezug in die Entwicklung: Die Zweiteilung in Bewegungsstrecke/Diagramm und Bedienung/Messwerte, die farbliche Zuordnung der Bewegungsarten und die Vergleichsfunktion wurden im weiteren Projekt beibehalten und funktional ausgearbeitet. Der Entwurf wurde später durch Versuchseinstellungen und differenzierte Zustandsanzeigen ergänzt. Diese Erweiterungen werden nicht den Checkpoint-Rückmeldungen zugeschrieben, sondern sind eigene, im Entwicklungsprozess dokumentierte Entscheidungen.

Quelle: Teams-Screenshot (25.11.2026, 12:22 Uhr) und rückblickende Angaben des Studierenden vom 13.12.2026. Die mündlichen Rückmeldungen werden sinngemäss, nicht als wörtliche Zitate wiedergegeben.

### Abgleich von Projektidee, mündlich vereinbartem Konzept und Endprodukt

| Merkmal | Ursprüngliche Idee | Mündlich vereinbartes Grundkonzept / dokumentierte Weiterentwicklung | Endprodukt |
| --- | --- | --- | --- |
| Fachlicher Schwerpunkt | Einholen und Überholen | Drei Bewegungsarten vergleichen | Graphform, Steigung und momentane Geschwindigkeit untersuchen |
| Bewegungsobjekte | Zwei gleichzeitig | Ein Objekt pro Versuch (im Originalchat ausgearbeitet) | Ein Objekt pro Versuch |
| Bewegungsarten | Gleichförmig | Gleichförmig, beschleunigt, verzögert | Gleichförmig, gleichmässig beschleunigt, gleichmässig verzögert |
| Parameter | Zwei Geschwindigkeiten | Zunächst feste Parameter (Originalchat) | Einstellbare Durchschnittsgeschwindigkeit 2–8 m/s und Dauer 5–15 s |
| Vergleich | Gleichzeitige Bewegungen | Vergleich der Graphen | Gespeicherte vollständige Versuche unter identischen Einstellungen |
| Diagramm | Weg-Zeit | Weg-Zeit | Weg-Zeit; momentane Geschwindigkeit als Messwert |

Die mündliche Zustimmung betrifft nach dem Bericht des Studierenden die grundlegende Umstellung auf drei Bewegungsarten. Die weiteren Details der mittleren Spalte stammen aus dem Originalchat zur Konzeptausarbeitung und sind nicht als einzeln genehmigte Anforderungen belegt. Mangels schriftlicher verbindlicher Projekteingabe ist ein formaler Soll-Ist-Abgleich mit einer solchen Eingabe nicht möglich.

Die in Schritt 3 gewählte Erweiterung um zwei einstellbare Versuchsparameter unterstützt selbstständiges Experimentieren bei kontrollierten Bedingungen. Der Gesamtweg ergibt sich aus Durchschnittsgeschwindigkeit mal Versuchsdauer. Das optionale Geschwindigkeit-Zeit-Diagramm wurde bewusst nicht umgesetzt, um das Weg-Zeit-Diagramm als didaktischen Kern zu sichern; es wäre eine sinnvolle spätere Erweiterung. Die momentane Geschwindigkeit wird bereits angezeigt. Eine zusätzliche formelle Genehmigung dieser späteren Entscheidungen ist nicht dokumentiert.

### Stand der Dokumentation

Die Vorgeschichte, Checkpoint-Erfahrungen, bestätigte Versionierung, README und Abhängigkeiten wurden in dieses Protokoll eingearbeitet. Die separate KI-Deklaration wurde um die Projektfindung, belegbare Angaben zu Schritt 1 und die Abschlussarbeiten ergänzt. Der vollständige Originalchat zu Schritt 1 liegt weiterhin nicht vor; die verfügbaren Originalprompts sind gekennzeichnet. Die bestehenden Python-Dateien wurden nicht geändert.

Status: Dokumentationsfassungen erstellt; lokale Übernahme und Kontrolle noch ausstehend.

## 10.4–10.7 – Noch ausstehende Abschlussarbeiten

- Lokale finale Syntax-, Test- und GUI-Kontrolle; Markdown-Kontrolle; finaler Commit, Push und Browserkontrolle des Repositorys.
- Aktuelle Screenshots und ZIP-Archiv aus dem finalen Stand erstellen und überprüfen.
- Mahara-Ansicht, GitHub-Link, Screenshots und ZIP-Archiv bereitstellen; tatsächliche Abgabe und Sichtbarkeit kontrollieren.
- Projektabschluss bestätigen und separate Lern- und Prüfungsvorbereitungsphase beginnen.

Diese Arbeiten sind zum Dokumentationsstand noch nicht als ausgeführt bestätigt. Keine neue Programmfunktion vorgesehen.

---

# Aktuelle Softwarearchitektur

## main.py

Zentrale Programmsteuerung, Zeitmessung, vier Simulationszustände,
Mausinteraktion (Auswahl, Regler, Drag und Vergleich), zentrale
Parameteraktualisierung, Bewegungsanimation, Graphpunktberechnung,
Speicherung abgeschlossener Versuche und Verwaltung der Versuchsreihen,
Vergleichszustand und Verbindung zwischen physikalischem Modell und
grafischer Darstellung.

## motion.py

Physikalische Konstanten, Bewegungsparameter und
wiederverwendbare Berechnungsfunktionen.

## visualization.py

Grafische Darstellung, Layout, Zeichenfunktionen,
Koordinatenumrechnung, dynamische Weg-Zeit-Graphen in Einzel- und
Vergleichsansicht, dynamische Vergleichslegende und zustandsabhängige
Bedienelemente mit zentraler Geometrie für Schaltflächen, Auswahlzeilen
und Regler.

## test_motion.py

13 automatisierte Testmethoden für das physikalische Modell.

## test_simulation.py

8 reproduzierbare Regressionstestmethoden für Programmsteuerung,
Interaktion und Darstellung mit simulierter Zeit und simuliertem py5.
Beide Testdateien sind Bestandteil des lokalen Projekts; die älteren
externen Skripte aus 7.4 und 8.4 bleiben ausserhalb.

## README.md

In Schritt 10.2 erstellt und lokal übernommen: Projektbeschreibung, Installation, Programmstart, Bedienung, Architektur, Tests, Grenzen und Quellen.

## requirements.txt

In Schritt 10.2 erstellt und lokal überprüft: py5==0.10.12a0.

## KI_Deklaration.md

Separate Dokumentation der KI-Nutzung.

## ENTWICKLUNGSPROTOKOLL.md

Entwicklungsentscheidungen, technische Herausforderungen,
Testergebnisse und Grundlagen der späteren Lernphase.


---

# Weitere Entwicklungsschritte

6. Simulationssteuerung – abgeschlossen und versioniert
7. Bewegungsauswahl und Parametersteuerung – abgeschlossen und versioniert
8. Vergleichsmodus – abgeschlossen und versioniert (bestätigt in 9.1)
9. Testing und Feinschliff – abgeschlossen, lokal getestet und mit c0c8878 versioniert; Remote-Tracking-Stand bestätigt
10. Dokumentation und Abschluss – 10.1–10.2 abgeschlossen, 10.3 Dokumentationsfassungen erstellt; finale Versionierung und Abgabe ausstehend

Nach Fertigstellung beginnt die separate Phase der
Erarbeitung des Programmierverständnisses anhand
des vollständigen finalen Programmcodes.
