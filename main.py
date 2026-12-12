
"""BewegungsLabor – Zentrale Programmsteuerung."""

from time import monotonic

import py5
import motion
import visualization as vis


# Versuchseinstellungen

average_speed = motion.MOTIONS["uniform"]["v0"]
duration = motion.SIMULATION_DURATION

selected_motion = "uniform"

motions = motion.create_motions(average_speed, duration)


# Zeitliche Auflösung des Weg-Zeit-Diagramms

GRAPH_SAMPLES_PER_SECOND = 20


# Simulationszustand

elapsed_time = 0.0
start_time = None


# Initialisierung

def settings():
    """Definiert die Fenstergrösse."""
    py5.size(vis.WINDOW_WIDTH, vis.WINDOW_HEIGHT)


def setup():
    """Initialisiert die grafische Benutzeroberfläche."""
    py5.window_title("BewegungsLabor")
    vis.setup_visualization()
    py5.frame_rate(30)


# Zeitmessung

def update_simulation_time():
    """Aktualisiert die Simulationszeit bis zum Versuchsende."""
    global elapsed_time, start_time

    if elapsed_time >= duration:
        return

    current_time = monotonic()

    # Vorläufiger automatischer Start beim ersten Bild
    if start_time is None:
        start_time = current_time

    elapsed_time = min(current_time - start_time, duration)


# Graphpunktberechnung

def create_graph_points(elapsed, position, v0, a):
    """Erzeugt Weg-Zeit-Punkte bis zur aktuellen Simulationszeit."""

    points = [(0.0, motion.distance(0.0, v0, a))]

    if elapsed <= 0:
        return points

    # Graphpunkte in festen zeitlichen Abständen berechnen
    sample_index = 1

    while sample_index / GRAPH_SAMPLES_PER_SECOND < elapsed:
        sample_time = sample_index / GRAPH_SAMPLES_PER_SECOND

        points.append(
            (sample_time, motion.distance(sample_time, v0, a))
        )

        sample_index += 1

    # Exakten aktuellen Endpunkt ergänzen
    points.append((elapsed, position))

    return points



# Darstellung


def draw():
    """Berechnet und zeichnet den aktuellen Simulationszustand."""
    update_simulation_time()

    parameters = motions[selected_motion]

    v0 = parameters["v0"]
    a = parameters["a"]

    total_distance = average_speed * duration

    position = motion.distance(elapsed_time, v0, a)
    speed = motion.velocity(elapsed_time, v0, a)

    # Rundungsabweichungen am Zielpunkt vermeiden
    position = min(position, total_distance)
    if elapsed_time >= duration:
        position = total_distance

    # Graphpunkte bis zur aktuellen Simulationszeit berechnen
    graph_points = create_graph_points(
        elapsed_time, position, v0, a
    )

    vis.draw_layout(
        selected_motion,
        average_speed,
        duration,
        elapsed_time,
        position,
        speed,
        total_distance,
        graph_points
    )



# Programmstart

if __name__ == "__main__":
    py5.run_sketch()
