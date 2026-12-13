# BewegungsLabor

**Drei Bewegungsarten im Weg-Zeit-Diagramm**

Leistungsnachweis im Modul «Projekt Applikation» · PHSG · HS26  
Natur und Technik · NaTech 7 · Sekundarstufe I

## Projektbeschreibung

Das BewegungsLabor ist eine interaktive Lernapplikation zur Untersuchung von Bewegungen. Ein Objekt bewegt sich auf einer horizontalen Strecke, während synchron ein Weg-Zeit-Diagramm entsteht. Die Lernenden können Versuchsbedingungen verändern, Vermutungen überprüfen und unterschiedliche Bewegungsverläufe vergleichen.

Bei identischer Durchschnittsgeschwindigkeit und Versuchsdauer legen alle drei Bewegungsarten denselben Gesamtweg zurück. Die unterschiedlichen Graphformen verdeutlichen, dass gleicher Gesamtweg und gleiche Versuchsdauer nicht denselben Bewegungsverlauf voraussetzen. Die Steigung des Weg-Zeit-Graphen entspricht der momentanen Geschwindigkeit.

## Funktionsumfang

- Gleichförmige, gleichmässig beschleunigte und gleichmässig verzögerte Bewegung
- Einstellbare Durchschnittsgeschwindigkeit von 2 bis 8 m/s und Versuchsdauer von 5 bis 15 s (jeweils ganzzahlige Stufen)
- Zeitbasierte Animation mit variablem Zielpunkt und synchronem Weg-Zeit-Diagramm
- Start, Pause, Weiter, Reset und automatisches Versuchsende
- Live-Anzeige von Zeit, Weg und momentaner Geschwindigkeit
- Zustandsabhängige Sperrung der Bedienelemente
- Automatische Speicherung abgeschlossener Versuche und Vergleich von zwei oder drei Bewegungsarten
- Feste Darstellungsskalen (0–120 m und 0–15 s) und konsistente Farbzuordnung

## Installation und Programmstart

### Lokal bestätigte Entwicklungsumgebung

| Komponente | Version |
| --- | --- |
| Betriebssystem | macOS |
| Python | 3.14.0 |
| Java | 19.0.1 |
| py5 | 0.10.12a0 |
| Entwicklungsumgebung | PyCharm 2025.2.3 |

Python und eine geeignete Java-Installation müssen vorhanden sein. Die Java-Mindestanforderung gemäss [py5-Installationsdokumentation](https://py5coding.org/content/install.html) beträgt 17. Für die Einrichtung unter macOS sind auch die [macOS-Hinweise von py5](https://py5coding.org/content/macos_users.html) zu beachten. PyCharm ist für den Programmstart nicht zwingend erforderlich.

### Neue Umgebung unter macOS einrichten

Das Repository herunterladen oder klonen und im Terminal in das Projektverzeichnis wechseln. Sicherstellen, dass `python3` auf die gewünschte Python-Installation verweist. Die folgenden Befehle sind für eine neue Umgebung gedacht:

```bash
python3 --version
java -version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

In einer bereits eingerichteten und funktionsfähigen `.venv` genügt der Startbefehl im Projektverzeichnis:

```bash
python main.py
```

Falls beim Start über die PyCharm-Run-Funktion kein Fenster erscheint, das Programm über das PyCharm-Terminal starten. Dieser Startweg wurde lokal erfolgreich erprobt.

## Bedienung

1. Eine Bewegungsart auswählen.
2. Durchschnittsgeschwindigkeit und Versuchsdauer über die Schieberegler einstellen (Standard: 5 m/s und 10 s).
3. Den Versuch mit **Start** beginnen. Bewegung, Graph und Messwerte beobachten.
4. Bei Bedarf mit **Pause** anhalten und mit **Weiter** fortsetzen. **Reset** setzt den aktuellen Versuch zurück.
5. Nach einem vollständigen Versuch eine andere Bewegungsart auswählen und unter denselben Bedingungen durchführen.
6. Sobald mindestens zwei unterschiedliche Bewegungsarten abgeschlossen sind, **Graphen vergleichen** wählen. Mit **Einzelansicht** zur normalen Diagrammdarstellung zurückkehren.

Während eines laufenden oder pausierten Versuchs sind Bewegungsauswahl, Versuchseinstellungen und Vergleich gesperrt. Reset bleibt möglich. Nach einem abgeschlossenen Versuch kann derselbe Versuch mit Reset und Start wiederholt werden.

### Vergleichslogik

Pro Bewegungsart wird der jeweils zuletzt vollständig abgeschlossene Graph der aktuellen Versuchsreihe im Arbeitsspeicher gespeichert. Ein abgebrochener Versuch ersetzt keine gespeicherten Daten. Reset und Bewegungswechsel erhalten die bisherigen Vergleichsgraphen. Eine tatsächliche Änderung der Durchschnittsgeschwindigkeit oder der Versuchsdauer beginnt dagegen eine neue Versuchsreihe und löscht die bisherigen Vergleichsdaten. Dadurch werden nur Graphen unter identischen Versuchsbedingungen gemeinsam dargestellt.

In der Vergleichsansicht beziehen sich Bewegungsstrecke und Messwerte weiterhin auf den aktuellen Einzelversuch.

## Softwarearchitektur

| Datei | Aufgabe |
| --- | --- |
| `main.py` | Programmablauf, Zeitmessung, Zustandsverwaltung, Interaktionen und Vergleichslogik |
| `motion.py` | Parametrisiertes physikalisches Modell, Weg- und Geschwindigkeitsberechnung |
| `visualization.py` | Grafische Oberfläche, Koordinatenumrechnung, Diagramm und Bedienelemente |
| `test_motion.py` | Automatisierte Tests des physikalischen Modells |
| `test_simulation.py` | Regressionstests der Steuerung und Darstellung mit simulierter Zeit und simuliertem py5 |
| `requirements.txt` | Direkt benötigte externe Python-Abhängigkeit |
| `ENTWICKLUNGSPROTOKOLL.md` | Entwicklungsverlauf, Entscheidungen und Funktionskontrollen |
| `KI_Deklaration.md` | Deklaration der KI-Unterstützung und verwendeten Quellen |

Das physikalische Modell ist unabhängig von der grafischen Darstellung. Die Programmsteuerung verbindet beide Bereiche. Die Simulation verwendet eine monotone Zeitquelle statt der Anzahl gezeichneter Bilder. Die vorgesehene Bildrate beträgt 30 FPS; der Graph wird mit 20 zeitlichen Abtastpunkten pro Sekunde und einem exakten aktuellen Endpunkt berechnet.

## Tests

Alle automatisierten Tests im Projektverzeichnis ausführen:

```bash
python -m unittest discover -v
```

Der lokal bestätigte Stand umfasst 21 bestandene Testmethoden:

- 13 Modelltests, darunter alle 77 einstellbaren Parameterkombinationen für drei Bewegungsarten (231 Bewegungsszenarien).
- 8 Regressionstestmethoden für Zeitmessung, Zustände, Graphpunkte, Versuchsreihen, Mausinteraktion und Darstellung.

Die Regressionstests verwenden Mocks und öffnen kein echtes Grafikfenster. Die grafische Oberfläche wurde zusätzlich manuell unter macOS überprüft.

## Grenzen und mögliche Weiterentwicklung

Die Applikation modelliert eindimensionale Bewegungen ohne Richtungswechsel. Der didaktische Fokus liegt bewusst auf dem Weg-Zeit-Diagramm. Ein zusätzliches Geschwindigkeit-Zeit-Diagramm wäre eine mögliche Erweiterung; die momentane Geschwindigkeit wird bereits als Messwert angezeigt. Versuchsdaten werden nicht dauerhaft gespeichert.

Die Anwendung wurde in der oben genannten macOS-Umgebung getestet. Eine vollständige Neuinstallation mit `requirements.txt`, die Ausführung auf anderen Betriebssystemen, die Unterrichtsprojektion und der Einsatz mit einer realen Schulklasse sind nicht als erfolgreich getestet dokumentiert. Die tatsächliche Bildrate wurde nicht instrumentell gemessen. Die Versionsangabe in `requirements.txt` fixiert py5, nicht sämtliche transitiven Abhängigkeiten.

## Quellen und KI-Deklaration

- [py5 – offizielle Dokumentation](https://py5coding.org/)
- [py5 0.10.12a0 – PyPI](https://pypi.org/project/py5/0.10.12a0/)
- [Python – Standardbibliothek](https://docs.python.org/3/library/)
- ChatGPT (OpenAI): Unterstützung bei Konzeption, Programmcode, Tests und Dokumentation

Die KI-generierten Programmteile, Prompts, Quellen sowie die eigenen Entscheidungen und Funktionskontrollen werden in [KI_Deklaration.md](KI_Deklaration.md) dokumentiert. Der Entwicklungsprozess ist im [ENTWICKLUNGSPROTOKOLL.md](ENTWICKLUNGSPROTOKOLL.md) nachvollziehbar festgehalten.
