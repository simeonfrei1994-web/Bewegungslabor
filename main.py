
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

simulation_state = "idle"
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


# Zeitmessung und Simulationssteuerung

def update_simulation_time():
    """Aktualisiert die Zeit nur während eines laufenden Versuchs."""
    global elapsed_time, start_time, simulation_state

    if simulation_state != "running":
        return

    elapsed_time = min(monotonic() - start_time, duration)

    if elapsed_time >= duration:
        simulation_state = "finished"
        start_time = None


def toggle_simulation():
    """Startet, pausiert oder setzt den aktuellen Versuch fort."""
    global simulation_state, start_time

    if simulation_state == "idle" or simulation_state == "paused":
        start_time = monotonic() - elapsed_time
        simulation_state = "running"

    elif simulation_state == "running":
        update_simulation_time()

        # Das reguläre Versuchsende hat Vorrang vor der Pause.
        if simulation_state == "running":
            simulation_state = "paused"
            start_time = None


def reset_simulation():
    """Setzt den aktuellen Versuch zurück, nicht seine Einstellungen."""
    global elapsed_time, start_time, simulation_state

    elapsed_time = 0.0
    start_time = None
    simulation_state = "idle"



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
        graph_points,
        simulation_state
    )

# Mausinteraktion

def point_in_bounds(mouse_x, mouse_y, bounds):
    """Prüft, ob ein Punkt innerhalb eines Rechtecks liegt."""
    x, y, w, h = bounds

    return (
        x <= mouse_x < x + w
        and y <= mouse_y < y + h
    )


def mouse_pressed():
    """Verarbeitet Mausklicks auf die Simulationssteuerung."""

    if py5.mouse_button != py5.LEFT:
        return

    mouse_x = py5.mouse_x
    mouse_y = py5.mouse_y

    if point_in_bounds(mouse_x, mouse_y, vis.PRIMARY_BUTTON):
        if simulation_state != "finished":
            toggle_simulation()

    elif point_in_bounds(mouse_x, mouse_y, vis.RESET_BUTTON):
        if simulation_state != "idle":
            reset_simulation()



# Programmstart

if __name__ == "__main__":
    py5.run_sketch()
