"""BewegungsLabor – Zentrale Programmsteuerung."""

import py5
import motion
import visualization as vis


# Versuchseinstellungen

average_speed = motion.MOTIONS["uniform"]["v0"]
duration = motion.SIMULATION_DURATION

selected_motion = "uniform"

motions = motion.create_motions(average_speed, duration)


# Simulationszustand

elapsed_time = 0.0


# Initialisierung

def settings():
    """Definiert die Fenstergrösse."""
    py5.size(vis.WINDOW_WIDTH, vis.WINDOW_HEIGHT)


def setup():
    """Initialisiert die grafische Benutzeroberfläche."""
    py5.window_title("BewegungsLabor")
    vis.setup_visualization()
    py5.frame_rate(30)


# Darstellung

def draw():
    """Berechnet und zeichnet den aktuellen Simulationszustand."""

    parameters = motions[selected_motion]

    v0 = parameters["v0"]
    a = parameters["a"]

    position = motion.distance(elapsed_time, v0, a)
    speed = motion.velocity(elapsed_time, v0, a)

    total_distance = average_speed * duration

    vis.draw_layout(
        selected_motion,
        average_speed,
        duration,
        elapsed_time,
        position,
        speed,
        total_distance
    )


# Programmstart

if __name__ == "__main__":
    py5.run_sketch()
