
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
active_slider = None

# Abgeschlossene Versuche der aktuellen Versuchsreihe
completed_trials = {}
comparison_active = False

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
        save_completed_trial()



def toggle_simulation():
    """Startet, pausiert oder setzt den aktuellen Versuch fort."""
    global simulation_state, start_time, comparison_active

    if simulation_state == "idle" or simulation_state == "paused":
        comparison_active = False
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
    global elapsed_time, start_time, simulation_state, comparison_active

    comparison_active = False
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


def save_completed_trial():
    """Speichert den vollständigen Graphen der aktuellen Bewegungsart."""
    parameters = motions[selected_motion]

    completed_trials[selected_motion] = create_graph_points(
        duration,
        average_speed * duration,
        parameters["v0"],
        parameters["a"]
    )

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
        simulation_state,
        settings_enabled=settings_are_editable(),
        completed_trials=completed_trials,
        comparison_enabled=comparison_is_available(),
        comparison_active=comparison_active
    )

# Mausinteraktion

def point_in_bounds(mouse_x, mouse_y, bounds):
    """Prüft, ob ein Punkt innerhalb eines Rechtecks liegt."""
    x, y, w, h = bounds

    return (
        x <= mouse_x < x + w
        and y <= mouse_y < y + h
    )



def settings_are_editable():
    """Erlaubt Einstellungsänderungen nur ausserhalb aktiver Versuche."""
    return simulation_state in ("idle", "finished")


def comparison_is_available():
    """Erlaubt den Vergleich ab zwei abgeschlossenen Bewegungsarten."""
    return settings_are_editable() and len(completed_trials) >= 2


def toggle_comparison():
    """Wechselt zwischen Einzel- und Vergleichsansicht."""
    global comparison_active

    if comparison_is_available():
        comparison_active = not comparison_active


def select_motion(motion_key):
    """Wechselt die Bewegungsart und setzt den Versuch zurück."""
    global selected_motion

    if not settings_are_editable() or motion_key == selected_motion:
        return

    selected_motion = motion_key
    reset_simulation()




def update_trial_settings(new_average_speed, new_duration):
    """Aktualisiert das Modell nur bei einer tatsächlichen Änderung."""
    global average_speed, duration, motions

    if not settings_are_editable():
        return

    if new_average_speed == average_speed and new_duration == duration:
        return

    # Physikalische Bewegungsparameter neu berechnen
    motions = motion.create_motions(new_average_speed, new_duration)

    average_speed = new_average_speed
    duration = new_duration

    # Neue Versuchsbedingungen beginnen eine neue Versuchsreihe.
    completed_trials.clear()
    reset_simulation()



def slider_value(slider_key, mouse_x):
    """Rechnet die Mausposition in einen gültigen ganzzahligen Wert um."""
    x1, x2, y = vis.slider_track(slider_key)

    config = vis.SLIDERS[slider_key]
    minimum = config["minimum"]
    maximum = config["maximum"]

    # Relative Position auf der Reglerbahn
    fraction = (mouse_x - x1) / (x2 - x1)
    fraction = max(0.0, min(1.0, fraction))

    # Auf die nächstgelegene ganzzahlige Stufe runden
    return minimum + int(fraction * (maximum - minimum) + 0.5)


def update_slider(slider_key, mouse_x):
    """Ändert ausschliesslich den ausgewählten Versuchsparameter."""
    value = slider_value(slider_key, mouse_x)

    if slider_key == "average_speed":
        update_trial_settings(value, duration)

    elif slider_key == "duration":
        update_trial_settings(average_speed, value)



def mouse_pressed():
    """Verarbeitet linke Mausklicks auf die Bedienelemente."""
    global active_slider

    if py5.mouse_button != py5.LEFT or active_slider is not None:
        return

    mouse_x = py5.mouse_x
    mouse_y = py5.mouse_y

    # Simulationssteuerung
    if point_in_bounds(mouse_x, mouse_y, vis.PRIMARY_BUTTON):
        if simulation_state != "finished":
            toggle_simulation()

    elif point_in_bounds(mouse_x, mouse_y, vis.RESET_BUTTON):
        if simulation_state != "idle" or comparison_active:
            reset_simulation()

    # Vergleichsmodus
    elif point_in_bounds(mouse_x, mouse_y, vis.COMPARISON_BUTTON):
        toggle_comparison()

    # Bewegungsauswahl und Versuchseinstellungen
    elif settings_are_editable():

        for index, motion_key in enumerate(vis.MOTION_LABELS):
            if point_in_bounds(mouse_x, mouse_y, vis.motion_row_bounds(index)):
                select_motion(motion_key)
                return

        for slider_key in vis.SLIDERS:
            if point_in_bounds(mouse_x, mouse_y, vis.slider_bounds(slider_key)):
                active_slider = slider_key
                update_slider(slider_key, mouse_x)
                return


def mouse_dragged():
    """Aktualisiert nur den Regler, an dem das Ziehen begonnen hat."""
    if (active_slider is not None and settings_are_editable()
            and py5.mouse_button == py5.LEFT):
        update_slider(active_slider, py5.mouse_x)


def mouse_released():
    """Beendet die Reglerinteraktion."""
    global active_slider

    active_slider = None



# Programmstart

if __name__ == "__main__":
    py5.run_sketch()
