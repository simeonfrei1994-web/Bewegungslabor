
"""Grafische Darstellung und Benutzeroberfläche des BewegungsLabors."""

import py5


# ============================================================
# 1. Fenster und Layout
# ============================================================

WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 680

MARGIN = 24
GAP = 20
PADDING = 16
PANEL_RADIUS = 12

LEFT_WIDTH = 772
RIGHT_X = MARGIN + LEFT_WIDTH + GAP
RIGHT_WIDTH = WINDOW_WIDTH - RIGHT_X - MARGIN

# Darstellungsbereiche: x, y, Breite, Höhe
TRACK_PANEL = (MARGIN, 94, LEFT_WIDTH, 160)
DIAGRAM_PANEL = (MARGIN, 274, LEFT_WIDTH, 382)

SELECTION_PANEL = (RIGHT_X, 94, RIGHT_WIDTH, 150)
SETTINGS_PANEL = (RIGHT_X, 256, RIGHT_WIDTH, 132)
CONTROLS_PANEL = (RIGHT_X, 400, RIGHT_WIDTH, 82)
MEASUREMENTS_PANEL = (RIGHT_X, 494, RIGHT_WIDTH, 94)
COMPARISON_PANEL = (RIGHT_X, 600, RIGHT_WIDTH, 56)

# Schaltflächen der Simulationssteuerung: x, y, Breite, Höhe
CONTROL_BUTTON_GAP = 8
CONTROL_BUTTON_WIDTH = (
    CONTROLS_PANEL[2] - 2 * PADDING - CONTROL_BUTTON_GAP
) / 2

PRIMARY_BUTTON = (
    CONTROLS_PANEL[0] + PADDING,
    CONTROLS_PANEL[1] + 36,
    CONTROL_BUTTON_WIDTH, 34
)

RESET_BUTTON = (
    PRIMARY_BUTTON[0] + CONTROL_BUTTON_WIDTH + CONTROL_BUTTON_GAP,
    PRIMARY_BUTTON[1],
    CONTROL_BUTTON_WIDTH, 34
)


# Schaltfläche für den Vergleichsmodus
COMPARISON_BUTTON = (
    COMPARISON_PANEL[0] + PADDING,
    COMPARISON_PANEL[1] + 10,
    245, 36
)



# Bewegungsstrecke
TRACK_X1 = MARGIN + 64
TRACK_X2 = MARGIN + LEFT_WIDTH - 32
TRACK_Y = 188

# Diagrammfläche
PLOT_X1 = TRACK_X1
PLOT_X2 = TRACK_X2
PLOT_Y1 = 352
PLOT_Y2 = 604

# Einstellbare Versuchsparameter
MIN_SPEED = 2
MAX_SPEED = 8
MIN_DURATION = 5
MAX_DURATION = 15

# Feste physikalische Darstellungsskalen
MAX_DISTANCE = MAX_SPEED * MAX_DURATION
MAX_TIME = MAX_DURATION


# ============================================================
# 2. Farben und Typografie
# ============================================================

BACKGROUND = "#F1F5F9"
WHITE = "#FFFFFF"
TEXT_PRIMARY = "#0F172A"
TEXT_SECONDARY = "#475569"
BORDER = "#CBD5E1"
GRID = "#E2E8F0"
AXIS = "#334155"

INACTIVE_BACKGROUND = "#E2E8F0"
INACTIVE_TEXT = "#64748B"
NEUTRAL_BACKGROUND = "#F8FAFC"

MOTION_COLORS = {
    "uniform": "#1D4ED8",
    "accelerated": "#0F766E",
    "decelerated": "#B45309"
}

MOTION_BACKGROUNDS = {
    "uniform": "#EFF6FF",
    "accelerated": "#F0FDFA",
    "decelerated": "#FFFBEB"
}

MOTION_LABELS = {
    "uniform": "Gleichförmig",
    "accelerated": "Gleichmässig beschleunigt",
    "decelerated": "Gleichmässig verzögert"
}

TITLE_SIZE = 32
SUBTITLE_SIZE = 18
HEADING_SIZE = 20
TEXT_SIZE = 16
SMALL_SIZE = 14
VALUE_SIZE = 24

font_regular = None
font_bold = None


# ============================================================
# 3. Initialisierung und grafische Hilfsfunktionen
# ============================================================

def setup_visualization():
    """Initialisiert Schriftarten und grundlegende Zeichenmodi."""

    global font_regular, font_bold

    font_regular = py5.create_font("SansSerif", 24)
    font_bold = py5.create_font("SansSerif.bold", 32)

    py5.rect_mode(py5.CORNER)
    py5.ellipse_mode(py5.CENTER)


def draw_text(value, x, y, size=TEXT_SIZE,
              color=TEXT_PRIMARY, bold=False, align=None):
    """Zeichnet Text mit einheitlicher Formatierung."""

    if align is None:
        align = py5.LEFT

    if bold:
        py5.text_font(font_bold)
    else:
        py5.text_font(font_regular)

    py5.text_size(size)
    py5.text_align(align, py5.BASELINE)
    py5.fill(color)
    py5.no_stroke()
    py5.text(str(value), x, y)


def draw_line(x1, y1, x2, y2, color=AXIS, weight=1):
    """Zeichnet eine Linie mit festgelegter Farbe und Stärke."""

    py5.stroke(color)
    py5.stroke_weight(weight)
    py5.line(x1, y1, x2, y2)


def draw_circle(x, y, diameter, color):
    """Zeichnet einen gefüllten Kreis ohne Umrandung."""

    py5.no_stroke()
    py5.fill(color)
    py5.circle(x, y, diameter)


def draw_box(x, y, w, h, color, outline=None, radius=6):
    """Zeichnet ein Rechteck mit optionaler Umrandung."""

    py5.fill(color)

    if outline is None:
        py5.no_stroke()
    else:
        py5.stroke(outline)
        py5.stroke_weight(1)

    py5.rect(x, y, w, h, radius)


def draw_panel(bounds, title=None):
    """Zeichnet einen einheitlichen Darstellungsbereich."""

    x, y, w, h = bounds

    draw_box(
        x, y, w, h,
        WHITE, BORDER, PANEL_RADIUS
    )

    if title is not None:
        draw_text(
            title,
            x + PADDING,
            y + 28,
            HEADING_SIZE,
            bold=True
        )


def draw_button(x, y, w, h, label, enabled=False, primary=False):
    """Zeichnet eine aktive oder inaktive Schaltfläche."""

    if not enabled:
        background = INACTIVE_BACKGROUND
        text_color = INACTIVE_TEXT
        outline = None

    elif primary:
        background = TEXT_PRIMARY
        text_color = WHITE
        outline = None

    else:
        background = WHITE
        text_color = TEXT_PRIMARY
        outline = BORDER

    draw_box(x, y, w, h, background, outline)

    draw_text(
        label,
        x + w / 2,
        y + h / 2 + 6,
        TEXT_SIZE,
        text_color,
        bold=enabled,
        align=py5.CENTER
    )



def format_value(value):
    """Formatiert einen Messwert mit einer Nachkommastelle."""

    return f"{value:.1f}".replace(".", ",")


# ============================================================
# 4. Umrechnung physikalischer Werte in Pixelkoordinaten
# ============================================================

def track_x(position):
    """Berechnet die horizontale Position auf der Strecke."""

    return TRACK_X1 + (
        position / MAX_DISTANCE
    ) * (TRACK_X2 - TRACK_X1)


def plot_x(time):
    """Berechnet die horizontale Diagrammposition."""

    return PLOT_X1 + (
        time / MAX_TIME
    ) * (PLOT_X2 - PLOT_X1)


def plot_y(distance):
    """Berechnet die vertikale Diagrammposition."""

    return PLOT_Y2 - (
        distance / MAX_DISTANCE
    ) * (PLOT_Y2 - PLOT_Y1)


# ============================================================
# 5. Kopfbereich
# ============================================================

def draw_header(simulation_state):
    """Zeichnet Titel, Untertitel und Simulationsstatus."""

    status_labels = {
        "idle": "Bereit",
        "running": "Versuch läuft",
        "paused": "Pausiert",
        "finished": "Versuch abgeschlossen"
    }

    draw_text(
        "BewegungsLabor",
        MARGIN, 46,
        TITLE_SIZE,
        bold=True
    )

    draw_text(
        "Drei Bewegungsarten im Weg-Zeit-Diagramm",
        MARGIN, 73,
        SUBTITLE_SIZE,
        TEXT_SECONDARY
    )

    draw_text(
        "Natur und Technik | 7. Schuljahr",
        WINDOW_WIDTH - MARGIN, 43,
        TEXT_SIZE,
        TEXT_SECONDARY,
        align=py5.RIGHT
    )

    draw_text(
        f"Status: {status_labels[simulation_state]}",
        WINDOW_WIDTH - MARGIN, 73,
        TEXT_SIZE,
        TEXT_PRIMARY,
        bold=True,
        align=py5.RIGHT
    )



# ============================================================
# 6. Bewegungsstrecke
# ============================================================

def draw_track(motion_key, position, total_distance):
    """Zeichnet Strecke, Zielmarkierung und Bewegungsobjekt."""

    x, y, w, h = TRACK_PANEL
    color = MOTION_COLORS[motion_key]

    draw_panel(TRACK_PANEL, "Bewegungsstrecke")

    draw_text(
        f"Gesamtweg: {total_distance:g} m",
        x + w - PADDING,
        y + 28,
        TEXT_SIZE,
        TEXT_SECONDARY,
        align=py5.RIGHT
    )

    # Horizontale Strecke
    draw_box(
        TRACK_X1,
        TRACK_Y - 4,
        TRACK_X2 - TRACK_X1,
        8,
        BORDER
    )

    # Streckenmarkierungen alle zehn Meter
    for distance in range(0, MAX_DISTANCE + 1, 10):

        px = track_x(distance)

        if distance % 20 == 0:
            tick_height = 12
        else:
            tick_height = 6

        draw_line(
            px, TRACK_Y + 4,
            px, TRACK_Y + 4 + tick_height,
            AXIS
        )

        if distance % 20 == 0:
            draw_text(
                f"{distance} m",
                px, TRACK_Y + 34,
                SMALL_SIZE,
                TEXT_SECONDARY,
                align=py5.CENTER
            )

    # Variabler Zielpunkt
    goal_x = track_x(total_distance)

    draw_line(
        goal_x, TRACK_Y - 30,
        goal_x, TRACK_Y + 8,
        AXIS, 2
    )

    draw_text(
        "Ziel",
        goal_x, TRACK_Y - 39,
        SMALL_SIZE,
        AXIS,
        bold=True,
        align=py5.CENTER
    )

    # Bewegungsobjekt
    draw_circle(
        track_x(position),
        TRACK_Y - 17,
        26,
        color
    )


# ============================================================
# 7. Weg-Zeit-Diagramm
# ============================================================


def draw_graph(motion_key, graph_points, show_endpoint=True):
    """Zeichnet einen Weg-Zeit-Graphen mit optionalem Endpunkt."""

    if not graph_points:
        return

    color = MOTION_COLORS[motion_key]

    # Aufeinanderfolgende Graphpunkte verbinden
    for index in range(1, len(graph_points)):
        t1, s1 = graph_points[index - 1]
        t2, s2 = graph_points[index]

        draw_line(
            plot_x(t1), plot_y(s1),
            plot_x(t2), plot_y(s2),
            color, 3
        )

    # Nur in der Einzelansicht den aktuellen Endpunkt hervorheben
    if show_endpoint:
        last_time, last_distance = graph_points[-1]

        draw_circle(
            plot_x(last_time),
            plot_y(last_distance),
            9,
            color
        )



def draw_comparison_legend(completed_trials):
    """Zeichnet die Legende mit automatisch berechneten Abständen."""

    x, y, w, h = DIAGRAM_PANEL

    line_width = 18
    label_gap = 6
    item_gap = 20

    # Nur abgeschlossene Bewegungsarten berücksichtigen
    keys = [
        key for key in MOTION_LABELS
        if key in completed_trials
    ]

    if not keys:
        return

    # Tatsächliche Breite der Beschriftungen ermitteln
    py5.text_font(font_regular)
    py5.text_size(SMALL_SIZE)

    item_widths = [
        line_width + label_gap + py5.text_width(MOTION_LABELS[key])
        for key in keys
    ]

    # Gesamte Legende rechtsbündig positionieren
    total_width = sum(item_widths) + item_gap * (len(keys) - 1)

    legend_x = x + w - PADDING - total_width
    legend_y = y + 57

    for key, item_width in zip(keys, item_widths):

        draw_line(
            legend_x, legend_y,
            legend_x + line_width, legend_y,
            MOTION_COLORS[key], 3
        )

        draw_text(
            MOTION_LABELS[key],
            legend_x + line_width + label_gap,
            legend_y + 5,
            SMALL_SIZE, TEXT_PRIMARY
        )

        legend_x += item_width + item_gap


def draw_diagram(motion_key, graph_points,
                 completed_trials, comparison_active):
    """Zeichnet Achsen und die Einzel- oder Vergleichsansicht."""

    x, y, w, h = DIAGRAM_PANEL

    draw_panel(DIAGRAM_PANEL, "Weg-Zeit-Diagramm")

    # Aktuelle Darstellungsart kennzeichnen
    if comparison_active:
        draw_text(
            "Vergleich | Strecke und Messwerte: Einzelversuch",
            x + w - PADDING, y + 28,
            SMALL_SIZE, TEXT_SECONDARY,
            align=py5.RIGHT
        )

        draw_comparison_legend(completed_trials)

    else:
        draw_text(
            "Einzelansicht",
            x + w - PADDING, y + 28,
            SMALL_SIZE, TEXT_SECONDARY,
            align=py5.RIGHT
        )

    # Horizontale Rasterlinien und Wegskala
    for distance in range(0, MAX_DISTANCE + 1, 20):

        py = plot_y(distance)

        draw_line(
            PLOT_X1, py,
            PLOT_X2, py,
            GRID
        )

        draw_text(
            distance,
            PLOT_X1 - 12, py + 5,
            SMALL_SIZE,
            TEXT_SECONDARY,
            align=py5.RIGHT
        )

    # Vertikale Rasterlinien und Zeitskala
    for time in range(0, MAX_TIME + 1):

        px = plot_x(time)

        draw_line(
            px, PLOT_Y1,
            px, PLOT_Y2,
            GRID
        )

        draw_text(
            time,
            px, PLOT_Y2 + 21,
            SMALL_SIZE,
            TEXT_SECONDARY,
            align=py5.CENTER
        )

    # Koordinatenachsen
    draw_line(
        PLOT_X1, PLOT_Y1,
        PLOT_X1, PLOT_Y2,
        AXIS, 2
    )

    draw_line(
        PLOT_X1, PLOT_Y2,
        PLOT_X2, PLOT_Y2,
        AXIS, 2
    )

    # Achsenbeschriftungen
    draw_text(
        "Weg s (m)",
        PLOT_X1, PLOT_Y1 - 12,
        TEXT_SIZE,
        AXIS
    )

    draw_text(
        "Zeit t (s)",
        PLOT_X2, PLOT_Y2 + 40,
        TEXT_SIZE,
        AXIS,
        align=py5.RIGHT
    )

    # Einzelgraph oder gespeicherte Vergleichsgraphen zeichnen
    if comparison_active:

        for key in MOTION_LABELS:

            if key in completed_trials:
                draw_graph(
                    key,
                    completed_trials[key],
                    show_endpoint=False
                )

    else:
        draw_graph(motion_key, graph_points)

# ============================================================
# 8. Auswahl der Bewegungsart
# ============================================================


def motion_row_bounds(index):
    """Liefert die gemeinsamen Zeichen- und Trefferkoordinaten."""
    x, y, w, h = SELECTION_PANEL

    return (
        x + PADDING,
        y + 36 + index * 35,
        w - 2 * PADDING,
        30
    )


def draw_motion_selection(selected_motion, enabled):
    """Zeichnet die Auswahlfelder passend zum Bedienzustand."""
    x, y, w, h = SELECTION_PANEL
    draw_panel(SELECTION_PANEL, "Bewegungsart")

    if not enabled:
        draw_text(
            "Gesperrt", x + w - PADDING, y + 28,
            SMALL_SIZE, INACTIVE_TEXT, align=py5.RIGHT
        )

    for index, motion_key in enumerate(MOTION_LABELS):
        row_x, row_y, row_w, row_h = motion_row_bounds(index)
        color = MOTION_COLORS[motion_key]
        selected = motion_key == selected_motion

        if selected:
            background = MOTION_BACKGROUNDS[motion_key] if enabled else INACTIVE_BACKGROUND
            outline = color
            circle_color = color
        elif enabled:
            background = NEUTRAL_BACKGROUND
            outline = BORDER
            circle_color = color
        else:
            background = INACTIVE_BACKGROUND
            outline = BORDER
            circle_color = INACTIVE_TEXT

        text_color = TEXT_PRIMARY if enabled or selected else INACTIVE_TEXT

        draw_box(
            row_x, row_y, row_w, row_h,
            background, outline
        )

        draw_circle(
            row_x + 14, row_y + row_h / 2,
            10, circle_color
        )

        draw_text(
            MOTION_LABELS[motion_key],
            row_x + 28, row_y + 21,
            TEXT_SIZE, text_color,
            bold=selected
        )

# ============================================================
# 9. Versuchseinstellungen
# ============================================================


SLIDERS = {
    "average_speed": {
        "label": "Durchschnittsgeschwindigkeit",
        "offset": 46,
        "minimum": MIN_SPEED,
        "maximum": MAX_SPEED,
        "unit": "m/s"
    },
    "duration": {
        "label": "Versuchsdauer",
        "offset": 92,
        "minimum": MIN_DURATION,
        "maximum": MAX_DURATION,
        "unit": "s"
    }
}

SLIDER_INSET = 10
SLIDER_TRACK_OFFSET = 15
SLIDER_HIT_RADIUS = 10


def slider_track(slider_key):
    """Liefert Anfang, Ende und Höhe der Reglerbahn."""
    x, y, w, h = SETTINGS_PANEL

    return (
        x + PADDING + SLIDER_INSET,
        x + w - PADDING - SLIDER_INSET,
        y + SLIDERS[slider_key]["offset"] + SLIDER_TRACK_OFFSET
    )


def slider_bounds(slider_key):
    """Liefert den Trefferbereich einschliesslich des Reglerknopfs."""
    x1, x2, y = slider_track(slider_key)
    r = SLIDER_HIT_RADIUS

    return (x1 - r, y - r, x2 - x1 + 2 * r + 1, 2 * r + 1)


def draw_slider(slider_key, value, enabled):
    """Zeichnet einen aktiven oder gesperrten Schieberegler."""
    config = SLIDERS[slider_key]
    minimum = config["minimum"]
    maximum = config["maximum"]

    x1, x2, slider_y = slider_track(slider_key)
    label_y = slider_y - SLIDER_TRACK_OFFSET

    color = TEXT_PRIMARY if enabled else INACTIVE_TEXT

    draw_text(
        config["label"],
        x1 - SLIDER_INSET, label_y,
        SMALL_SIZE, TEXT_SECONDARY
    )

    draw_text(
        f"{value:g} {config['unit']}",
        x2 + SLIDER_INSET, label_y,
        TEXT_SIZE, TEXT_PRIMARY,
        bold=True, align=py5.RIGHT
    )

    # Position des Reglerknopfs
    fraction = (value - minimum) / (maximum - minimum)
    handle_x = x1 + fraction * (x2 - x1)

    # Reglerbahn und Reglerknopf
    draw_box(
        x1, slider_y - 2,
        x2 - x1, 4, BORDER
    )

    draw_line(
        x1, slider_y,
        handle_x, slider_y,
        color, 4
    )

    draw_circle(
        handle_x, slider_y,
        14, color
    )

    # Beschriftung der Grenzwerte
    draw_text(
        minimum, x1, label_y + 31,
        12, TEXT_SECONDARY,
        align=py5.CENTER
    )

    draw_text(
        maximum, x2, label_y + 31,
        12, TEXT_SECONDARY,
        align=py5.CENTER
    )


def draw_settings(average_speed, duration, enabled):
    """Zeichnet die Versuchseinstellungen passend zum Zustand."""
    x, y, w, h = SETTINGS_PANEL

    draw_panel(SETTINGS_PANEL, "Versuchseinstellungen")

    if not enabled:
        draw_text(
            "Gesperrt",
            x + w - PADDING, y + 28,
            SMALL_SIZE, INACTIVE_TEXT,
            align=py5.RIGHT
        )

    draw_slider("average_speed", average_speed, enabled)
    draw_slider("duration", duration, enabled)






# ============================================================
# 10. Simulationssteuerung
# ============================================================


def draw_controls(simulation_state, comparison_active):
    """Zeichnet die Steuerung passend zum Simulationszustand."""

    draw_panel(CONTROLS_PANEL, "Steuerung")

    primary_labels = {
        "idle": "Start",
        "running": "Pause",
        "paused": "Weiter",
        "finished": "Beendet"
    }

    draw_button(
        *PRIMARY_BUTTON,
        primary_labels[simulation_state],
        enabled=simulation_state != "finished",
        primary=True
    )

    draw_button(
        *RESET_BUTTON,
        "Reset",
        enabled=simulation_state != "idle" or comparison_active
    )



# ============================================================
# 11. Aktuelle Messwerte
# ============================================================

def draw_measurements(elapsed, position, speed):
    """Zeichnet Zeit, Weg und momentane Geschwindigkeit."""

    x, y, w, h = MEASUREMENTS_PANEL

    draw_panel(MEASUREMENTS_PANEL, "Aktuelle Messwerte")

    measurements = [
        ("Zeit t", elapsed, "s"),
        ("Weg s", position, "m"),
        ("Geschw. v", speed, "m/s")
    ]

    column_width = (w - 2 * PADDING) / 3

    for index, measurement in enumerate(measurements):

        label, value, unit = measurement

        center_x = (
            x + PADDING
            + column_width * (index + 0.5)
        )

        draw_text(
            label,
            center_x, y + 49,
            SMALL_SIZE,
            TEXT_SECONDARY,
            align=py5.CENTER
        )

        draw_text(
            f"{format_value(value)} {unit}",
            center_x, y + 76,
            VALUE_SIZE - 2,
            TEXT_PRIMARY,
            bold=True,
            align=py5.CENTER
        )

        if index < 2:

            separator_x = (
                x + PADDING
                + column_width * (index + 1)
            )

            draw_line(
                separator_x, y + 39,
                separator_x, y + 79,
                GRID
            )


# ============================================================
# 12. Vergleichsmodus
# ============================================================



def draw_comparison(completed_count, comparison_enabled, comparison_active):
    """Zeichnet Vergleichsschaltfläche und Versuchszähler."""
    x, y, w, h = COMPARISON_PANEL

    draw_panel(COMPARISON_PANEL)

    label = "Einzelansicht" if comparison_active else "Graphen vergleichen"

    draw_button(
        *COMPARISON_BUTTON,
        label,
        enabled=comparison_enabled,
        primary=comparison_active
    )

    draw_text(
        f"{completed_count} / 3",
        x + w - PADDING,
        y + 34,
        TEXT_SIZE,
        TEXT_SECONDARY,
        align=py5.RIGHT
    )



# ============================================================
# 13. Gesamte Benutzeroberfläche
# ============================================================







def draw_layout(motion_key, average_speed, duration,
                elapsed, position, speed, total_distance,
                graph_points, simulation_state, settings_enabled,
                completed_trials, comparison_enabled, comparison_active):
    """Zeichnet die vollständige Benutzeroberfläche."""

    py5.background(BACKGROUND)

    draw_header(simulation_state)

    draw_track(
        motion_key,
        position,
        total_distance
    )

    draw_diagram(
        motion_key,
        graph_points,
        completed_trials,
        comparison_active
    )

    draw_motion_selection(motion_key, settings_enabled)

    draw_settings(average_speed, duration, settings_enabled)

    draw_controls(simulation_state, comparison_active)

    draw_measurements(elapsed, position, speed)

    draw_comparison(
        len(completed_trials),
        comparison_enabled,
        comparison_active
    )

