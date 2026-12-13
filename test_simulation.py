"""Regressionstests für Steuerung und Darstellung des BewegungsLabors.

Die Anwendung wird mit simulierter Zeit und simuliertem py5 geladen.
Es wird kein echtes Fenster geöffnet. Modelltests: test_motion.py.
"""

import importlib.util
import sys
import unittest
from itertools import combinations
from pathlib import Path
from unittest.mock import Mock, call, patch

import motion


PROJECT = Path(__file__).resolve().parent
KEYS = ("uniform", "accelerated", "decelerated")


def load_module(name, filename):
    """Lädt eine separate Modulinstanz aus einer Projektdatei."""
    spec = importlib.util.spec_from_file_location(name, PROJECT / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestSimulation(unittest.TestCase):
    def setUp(self):
        self.py5 = Mock()
        self.py5.LEFT = 37
        self.py5.RIGHT = 39
        self.py5.CENTER = 3
        with patch.dict(sys.modules, {"py5": self.py5}):
            self.vis = load_module("_test_visualization", "visualization.py")
            with patch.dict(sys.modules, {"visualization": self.vis}):
                self.sim = load_module("_test_main", "main.py")
        self.clock = Mock(return_value=100.0)
        self.sim.monotonic = self.clock

    def click(self, bounds, button=None):
        x, y, w, h = bounds
        self.py5.mouse_x = x + w / 2
        self.py5.mouse_y = y + h / 2
        self.py5.mouse_button = self.py5.LEFT if button is None else button
        self.sim.mouse_pressed()
        self.sim.mouse_released()

    def finish(self, key):
        self.sim.select_motion(key)
        self.sim.reset_simulation()
        self.sim.toggle_simulation()
        self.clock.return_value += self.sim.duration + 1
        self.sim.update_simulation_time()
        self.assertEqual(self.sim.simulation_state, "finished")

    def test_time_and_completion(self):
        """Start, Pause, Weiter, Abschlussvorrang und einmalige Speicherung."""
        sim = self.sim
        sim.toggle_simulation()
        self.clock.return_value = 103.0
        sim.toggle_simulation()
        self.assertEqual(sim.simulation_state, "paused")
        self.assertEqual(sim.elapsed_time, 3.0)
        self.assertIsNone(sim.start_time)
        self.assertEqual(sim.completed_trials, {})
        self.clock.return_value = 130.0
        sim.update_simulation_time()
        self.assertEqual(sim.elapsed_time, 3.0)
        sim.toggle_simulation()
        self.clock.return_value = 132.0
        sim.update_simulation_time()
        self.assertEqual(sim.elapsed_time, 5.0)
        self.clock.return_value = 140.0
        with patch.object(sim, "save_completed_trial", wraps=sim.save_completed_trial) as save:
            sim.toggle_simulation()
            self.assertEqual(sim.simulation_state, "finished")
            self.assertEqual(sim.elapsed_time, 10.0)
            self.assertIsNone(sim.start_time)
            sim.update_simulation_time()
            sim.toggle_simulation()
            save.assert_called_once_with()
        self.assertEqual(sim.completed_trials["uniform"][-1], (10.0, 50.0))

    def test_series_lifecycle(self):
        """Abbruch, Wiederholung, Vergleich und neue Versuchsbedingungen."""
        sim = self.sim
        self.finish("uniform")
        original = sim.completed_trials["uniform"]
        sim.reset_simulation()
        sim.toggle_simulation()
        self.clock.return_value += 2
        sim.update_simulation_time()
        sim.reset_simulation()
        self.assertIs(sim.completed_trials["uniform"], original)
        self.finish("uniform")
        self.assertEqual(len(sim.completed_trials), 1)
        self.assertEqual(sim.completed_trials["uniform"], original)
        self.assertIsNot(sim.completed_trials["uniform"], original)
        self.finish("accelerated")
        sim.toggle_comparison()
        self.assertTrue(sim.comparison_active)
        old_trials = sim.completed_trials.copy()
        old_time = sim.elapsed_time
        sim.select_motion("accelerated")
        sim.update_trial_settings(5, 10)
        self.assertTrue(sim.comparison_active)
        self.assertEqual(sim.elapsed_time, old_time)
        self.assertEqual(sim.completed_trials, old_trials)
        sim.toggle_comparison()
        self.assertFalse(sim.comparison_active)
        self.assertEqual(sim.elapsed_time, old_time)
        sim.toggle_comparison()
        sim.reset_simulation()
        self.assertFalse(sim.comparison_active)
        self.assertEqual(sim.completed_trials, old_trials)
        sim.toggle_comparison()
        sim.select_motion("decelerated")
        self.assertFalse(sim.comparison_active)
        sim.toggle_comparison()
        sim.toggle_simulation()
        self.assertFalse(sim.comparison_active)
        sim.reset_simulation()
        sim.toggle_comparison()
        sim.update_trial_settings(7, 9)
        self.assertEqual((sim.average_speed, sim.duration), (7, 9))
        self.assertEqual(sim.completed_trials, {})
        self.assertFalse(sim.comparison_active)
        self.assertEqual((sim.simulation_state, sim.elapsed_time), ("idle", 0.0))
        sim.update_trial_settings(5, 10)
        self.assertEqual(sim.completed_trials, {})

    def test_availability_and_comparison_labels(self):
        """Alle 16 Kombinationen aus Zustand und Anzahl fertiger Arten."""
        sim, vis = self.sim, self.vis
        for state in ("idle", "running", "paused", "finished"):
            for count in range(4):
                with self.subTest(state=state, count=count):
                    sim.simulation_state = state
                    sim.completed_trials = {key: [] for key in KEYS[:count]}
                    sim.comparison_active = False
                    editable = state in ("idle", "finished")
                    available = editable and count >= 2
                    self.assertEqual(sim.settings_are_editable(), editable)
                    self.assertEqual(sim.comparison_is_available(), available)
                    sim.toggle_comparison()
                    self.assertEqual(sim.comparison_active, available)
                    sim.toggle_comparison()
                    self.assertFalse(sim.comparison_active)
                    if count == 0:
                        label = "2 Bewegungsarten nötig"
                    elif count == 1:
                        label = "Noch 1 andere Art"
                    elif available:
                        label = "Graphen vergleichen"
                    else:
                        label = "Vergleich gesperrt"
                    with patch.object(vis, "draw_panel"), patch.object(vis, "draw_button") as button, patch.object(vis, "draw_text") as text:
                        vis.draw_comparison(count, available, False)
                        button.assert_called_once_with(*vis.COMPARISON_BUTTON, label, enabled=available, primary=False)
                        self.assertEqual(text.call_args.args[0], f"{count} / 3")
                        if available:
                            button.reset_mock()
                            vis.draw_comparison(count, available, True)
                            button.assert_called_once_with(*vis.COMPARISON_BUTTON, "Einzelansicht", enabled=True, primary=True)
                    with patch.object(vis, "draw_panel"), patch.object(vis, "draw_button") as button:
                        vis.draw_controls(state, False)
                        primary = {"idle": "Start", "running": "Pause", "paused": "Weiter", "finished": "Beendet"}[state]
                        self.assertEqual(button.call_args_list, [
                            call(*vis.PRIMARY_BUTTON, primary, enabled=state != "finished", primary=True),
                            call(*vis.RESET_BUTTON, "Reset", enabled=state != "idle")
                        ])
                        if available and state == "idle":
                            button.reset_mock()
                            vis.draw_controls(state, True)
                            self.assertEqual(button.call_args_list[1], call(*vis.RESET_BUTTON, "Reset", enabled=True))

    def test_all_saved_graphs(self):
        """Alle 231 Graphen mit normierten analytischen Sollwerten."""
        sim = self.sim
        for speed in range(2, 9):
            for duration in range(5, 16):
                sim.update_trial_settings(speed, duration)
                total = speed * duration
                for key in KEYS:
                    with self.subTest(speed=speed, duration=duration, motion=key):
                        self.finish(key)
                        points = sim.completed_trials[key]
                        self.assertEqual(len(points), 20 * duration + 1)
                        self.assertEqual(points[0], (0.0, 0.0))
                        self.assertEqual(points[-1], (duration, total))
                        for index, (t, s) in enumerate(points):
                            self.assertAlmostEqual(t, index / 20)
                            u = t / duration
                            expected = {"uniform": u, "accelerated": u*u, "decelerated": 2*u-u*u}[key]
                            self.assertAlmostEqual(s, total * expected)
                for a, b, c in zip(*(sim.completed_trials[key] for key in KEYS)):
                    self.assertLessEqual(b[1], a[1] + 1e-9)
                    self.assertLessEqual(a[1], c[1] + 1e-9)

    def test_partial_graph_and_coordinates(self):
        """Abtastung, exakter Endpunkt und feste Bildschirmkoordinaten."""
        sim, vis = self.sim, self.vis
        for elapsed, count in ((0, 1), (0.01, 2), (0.05, 2), (0.051, 3), (1.23, 26)):
            with self.subTest(elapsed=elapsed):
                points = sim.create_graph_points(elapsed, 5 * elapsed, 5, 0)
                self.assertEqual(len(points), count)
                self.assertEqual(points[-1], (elapsed, 5 * elapsed))
                self.assertEqual(len({t for t, s in points}), len(points))
        self.assertEqual(vis.track_x(0), vis.TRACK_X1)
        self.assertEqual(vis.track_x(120), vis.TRACK_X2)
        self.assertEqual(vis.plot_x(0), vis.PLOT_X1)
        self.assertEqual(vis.plot_x(15), vis.PLOT_X2)
        self.assertEqual(vis.plot_y(0), vis.PLOT_Y2)
        self.assertEqual(vis.plot_y(120), vis.PLOT_Y1)
        self.assertAlmostEqual(vis.track_x(60), (vis.TRACK_X1 + vis.TRACK_X2) / 2)
        self.assertAlmostEqual(vis.plot_y(60), (vis.PLOT_Y1 + vis.PLOT_Y2) / 2)

    def test_mouse_and_sliders(self):
        """Mausklicks, alle Reglerstufen, Drag-Grenzen und Sperrung."""
        sim, vis = self.sim, self.vis
        for index, key in enumerate(KEYS):
            self.click(vis.motion_row_bounds(index))
            self.assertEqual(sim.selected_motion, key)
        for key, minimum, maximum in (("average_speed", 2, 8), ("duration", 5, 15)):
            x1, x2, y = vis.slider_track(key)
            for value in range(minimum, maximum + 1):
                x = x1 + (value - minimum) / (maximum - minimum) * (x2 - x1)
                self.assertEqual(sim.slider_value(key, x), value)
                self.click((x, y, 0, 0))
                self.assertEqual(getattr(sim, key), value)
            self.assertEqual(sim.slider_value(key, x1 - 100), minimum)
            self.assertEqual(sim.slider_value(key, x2 + 100), maximum)
        sim.update_trial_settings(5, 10)
        x1, x2, y = vis.slider_track("average_speed")
        self.py5.mouse_x, self.py5.mouse_y = (x1+x2)/2, y
        sim.mouse_pressed()
        self.assertEqual(sim.active_slider, "average_speed")
        self.py5.mouse_x = x2 + 100
        self.py5.mouse_y = vis.slider_track("duration")[2]
        sim.mouse_dragged()
        self.assertEqual((sim.average_speed, sim.duration), (8, 10))
        sim.mouse_released()
        self.assertIsNone(sim.active_slider)
        self.py5.mouse_x = x1
        sim.mouse_dragged()
        self.assertEqual(sim.average_speed, 8)
        self.click(vis.motion_row_bounds(0), button=self.py5.RIGHT)
        self.assertEqual(sim.selected_motion, "decelerated")
        self.click((0, 0, 2, 2))
        self.assertEqual(sim.simulation_state, "idle")
        self.click(vis.PRIMARY_BUTTON)
        self.assertEqual(sim.simulation_state, "running")
        for state in ("running", "paused"):
            self.assertEqual(sim.simulation_state, state)
            self.click(vis.motion_row_bounds(0))
            self.click((x1, y, 0, 0))
            self.click(vis.COMPARISON_BUTTON)
            self.assertEqual((sim.selected_motion, sim.average_speed), ("decelerated", 8))
            self.assertFalse(sim.comparison_active)
            if state == "running":
                self.click(vis.PRIMARY_BUTTON)
        self.click(vis.RESET_BUTTON)
        self.assertEqual(sim.simulation_state, "idle")
        for bounds in (vis.PRIMARY_BUTTON, vis.RESET_BUTTON, vis.COMPARISON_BUTTON):
            x, y, w, h = bounds
            self.assertTrue(sim.point_in_bounds(x, y, bounds))
            self.assertFalse(sim.point_in_bounds(x+w, y, bounds))
            self.assertFalse(sim.point_in_bounds(x, y+h, bounds))

    def test_draw_dispatch_and_measurements(self):
        """Gemeinsame Zeitbasis, Sollwerte und Übergabe an die Darstellung."""
        sim, vis = self.sim, self.vis
        for key, distance, velocity in (("uniform", 25, 5), ("accelerated", 12.5, 5), ("decelerated", 37.5, 5)):
            sim.select_motion(key)
            sim.reset_simulation()
            sim.toggle_simulation()
            self.clock.return_value += 5
            with patch.object(vis, "draw_layout") as layout:
                sim.draw()
                args, kwargs = layout.call_args
                self.assertEqual(args[:7], (key, 5, 10, 5, distance, velocity, 50))
                self.assertEqual(args[7][-1], (5, distance))
                self.assertEqual(args[8], "running")
                self.assertFalse(kwargs["settings_enabled"])
                self.assertFalse(kwargs["comparison_enabled"])
                self.assertFalse(kwargs["comparison_active"])
            sim.reset_simulation()
        self.finish("uniform")
        self.finish("accelerated")
        self.click(vis.COMPARISON_BUTTON)
        with patch.object(vis, "draw_layout") as layout:
            sim.draw()
            args, kwargs = layout.call_args
            self.assertEqual(args[3:7], (10, 50, 10, 50))
            self.assertTrue(kwargs["settings_enabled"])
            self.assertTrue(kwargs["comparison_enabled"])
            self.assertTrue(kwargs["comparison_active"])
            self.assertEqual(set(kwargs["completed_trials"]), {"uniform", "accelerated"})
        # Auch die vollständige Zeichenkette ohne echtes Fenster ausführen.
        self.py5.text_width.return_value = 100
        sim.settings()
        sim.setup()
        sim.draw()
        self.py5.size.assert_called_once_with(vis.WINDOW_WIDTH, vis.WINDOW_HEIGHT)
        self.py5.background.assert_called_once_with(vis.BACKGROUND)

    def test_diagram_and_legend(self):
        """Einzel-/Vergleichsdarstellung und Legendenabstände im Mock."""
        vis = self.vis
        points = [(0, 0), (1, 5)]
        trials = {key: points for key in KEYS}
        with patch.object(vis, "draw_graph") as graph, patch.object(vis, "draw_comparison_legend") as legend:
            vis.draw_diagram("uniform", points, trials, False)
            graph.assert_called_once_with("uniform", points)
            legend.assert_not_called()
            graph.reset_mock()
            vis.draw_diagram("uniform", points, trials, True)
            self.assertEqual(graph.call_args_list, [call(key, points, show_endpoint=False) for key in KEYS])
            legend.assert_called_once_with(trials)
        with patch.object(vis, "draw_circle") as circle, patch.object(vis, "draw_line") as line:
            vis.draw_graph("uniform", points)
            line.assert_called_once()
            circle.assert_called_once_with(vis.plot_x(1), vis.plot_y(5), 9, vis.MOTION_COLORS["uniform"])
            circle.reset_mock()
            vis.draw_graph("uniform", points, show_endpoint=False)
            circle.assert_not_called()
        # Simulierte, absichtlich unterschiedliche Schriftbreiten.
        widths = dict(zip((vis.MOTION_LABELS[key] for key in KEYS), (86, 190, 164)))
        self.py5.text_width.side_effect = widths.__getitem__
        for keys in (*combinations(KEYS, 2), KEYS):
            with self.subTest(keys=keys), patch.object(vis, "draw_line") as line, patch.object(vis, "draw_text") as text:
                vis.draw_comparison_legend({key: points for key in reversed(keys)})
                self.assertEqual(len(line.call_args_list), len(keys))
                self.assertEqual(len(text.call_args_list), len(keys))
                end = vis.DIAGRAM_PANEL[0] + vis.PADDING
                for key, line_call, text_call in zip(keys, line.call_args_list, text.call_args_list):
                    x1, y1, x2, y2, color, weight = line_call.args
                    label, x, y, size, text_color = text_call.args
                    self.assertGreaterEqual(x1, end)
                    self.assertEqual((x2-x1, y2-y1, x-x2), (18, 0, 6))
                    self.assertEqual((color, weight), (vis.MOTION_COLORS[key], 3))
                    self.assertEqual((label, size), (vis.MOTION_LABELS[key], vis.SMALL_SIZE))
                    end = x + widths[label] + 20
                self.assertAlmostEqual(end - 20, vis.DIAGRAM_PANEL[0] + vis.DIAGRAM_PANEL[2] - vis.PADDING)


if __name__ == "__main__":
    unittest.main()
