"""
BewegungsLabor – Automatisierte Tests.

Überprüft das physikalische Bewegungsmodell anhand
mathematischer Referenzwerte und besonderer Grenzfälle.
"""

import unittest
import motion
from motion import MOTIONS, distance, velocity



class TestMotion(unittest.TestCase):

    def assert_motion(self, t, v0, a, expected_s, expected_v):
        """Vergleicht berechneten Weg und Geschwindigkeit."""

        self.assertAlmostEqual(
            distance(t, v0, a), expected_s
        )
        self.assertAlmostEqual(
            velocity(t, v0, a), expected_v
        )

    def test_start(self):
        """Überprüft die Startwerte aller Bewegungsarten."""

        expected = {
            "uniform": 5.0,
            "accelerated": 0.0,
            "decelerated": 10.0,
        }

        for key, expected_v in expected.items():
            with self.subTest(motion=key):
                motion = MOTIONS[key]

                self.assert_motion(
                    0, motion["v0"], motion["a"],
                    0.0, expected_v
                )

    def test_intermediate_values(self):
        """Überprüft die Werte nach 2 und 5 Sekunden."""

        reference_values = [
            ("uniform", 2, 10.0, 5.0),
            ("uniform", 5, 25.0, 5.0),
            ("accelerated", 2, 2.0, 2.0),
            ("accelerated", 5, 12.5, 5.0),
            ("decelerated", 2, 18.0, 8.0),
            ("decelerated", 5, 37.5, 5.0),
        ]

        for key, t, expected_s, expected_v in reference_values:
            with self.subTest(motion=key, time=t):
                motion = MOTIONS[key]

                self.assert_motion(
                    t, motion["v0"], motion["a"],
                    expected_s, expected_v
                )

    def test_end(self):
        """Alle Bewegungen erreichen nach 10 s genau 50 m."""

        expected = {
            "uniform": 5.0,
            "accelerated": 10.0,
            "decelerated": 0.0,
        }

        for key, expected_v in expected.items():
            with self.subTest(motion=key):
                motion = MOTIONS[key]

                self.assert_motion(
                    10, motion["v0"], motion["a"],
                    50.0, expected_v
                )

    def test_early_stop(self):
        """Ein Objekt bleibt nach dem Abbremsen stehen."""

        # Vor dem Stillstand
        self.assert_motion(2, 6, -2, 8.0, 2.0)

        # Genau beim Stillstand
        self.assert_motion(3, 6, -2, 9.0, 0.0)

        # Nach dem Stillstand
        self.assert_motion(5, 6, -2, 9.0, 0.0)
        self.assert_motion(10, 6, -2, 9.0, 0.0)

    def test_initially_stationary(self):
        """Ein stehendes Objekt bewegt sich nicht rückwärts."""

        self.assert_motion(5, 0, -1, 0.0, 0.0)
        self.assert_motion(5, 0, 0, 0.0, 0.0)

    def test_negative_time(self):
        """Negative Zeit wird als Startzeit behandelt."""

        self.assert_motion(-2, 5, 0, 0.0, 5.0)
        self.assert_motion(-2, 0, 1, 0.0, 0.0)
        self.assert_motion(-2, 10, -1, 0.0, 10.0)

    def test_negative_initial_velocity(self):
        """Negative Anfangsgeschwindigkeiten sind unzulässig."""

        with self.assertRaises(ValueError):
            distance(5, -1, 0)

        with self.assertRaises(ValueError):
            velocity(5, -1, 0)

    def test_extended_duration(self):
        """Das Bewegungsmodell ist nicht auf 10 s begrenzt."""

        self.assert_motion(12, 5, 0, 60.0, 5.0)
        self.assert_motion(12, 0, 1, 72.0, 12.0)
        self.assert_motion(12, 10, -1, 50.0, 0.0)



class TestVariableMotions(unittest.TestCase):
    """Tests für das parametrisierte Bewegungsmodell."""

    def test_standard_parameters(self):
        """Die Standardwerte entsprechen dem ursprünglichen Modell."""
        self.assertEqual(
            motion.create_motions(5, 10),
            motion.MOTIONS
        )

    def test_all_parameter_combinations(self):
        """Prüft alle 231 vorgesehenen Bewegungsszenarien."""

        for average_speed in range(2, 9):
            for duration in range(5, 16):

                motions = motion.create_motions(
                    average_speed, duration
                )

                expected_distance = average_speed * duration

                for key, parameters in motions.items():

                    with self.subTest(
                        speed=average_speed,
                        duration=duration,
                        motion_type=key
                    ):
                        v0 = parameters["v0"]
                        a = parameters["a"]

                        # Weg am Anfang und Ende
                        self.assertAlmostEqual(
                            motion.distance(0, v0, a), 0
                        )
                        self.assertAlmostEqual(
                            motion.distance(duration, v0, a),
                            expected_distance
                        )

                        # Geschwindigkeit zur Versuchsmitte
                        self.assertAlmostEqual(
                            motion.velocity(duration / 2, v0, a),
                            average_speed
                        )

                        # Bewegungsartspezifische Eigenschaften
                        if key == "uniform":
                            expected_start = average_speed
                            expected_end = average_speed
                            expected_middle_distance = expected_distance / 2
                            expected_acceleration = 0

                        elif key == "accelerated":
                            expected_start = 0
                            expected_end = 2 * average_speed
                            expected_middle_distance = expected_distance / 4
                            expected_acceleration = 2 * average_speed / duration

                        else:
                            expected_start = 2 * average_speed
                            expected_end = 0
                            expected_middle_distance = 3 * expected_distance / 4
                            expected_acceleration = -2 * average_speed / duration

                        self.assertAlmostEqual(
                            a, expected_acceleration
                        )
                        self.assertAlmostEqual(
                            motion.velocity(0, v0, a),
                            expected_start
                        )
                        self.assertAlmostEqual(
                            motion.velocity(duration, v0, a),
                            expected_end
                        )
                        self.assertAlmostEqual(
                            motion.distance(duration / 2, v0, a),
                            expected_middle_distance
                        )

    def test_invalid_average_speed(self):
        """Ungültige Durchschnittsgeschwindigkeiten werden abgelehnt."""

        for value in (0, -1, float("inf"), float("-inf"), float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    motion.create_motions(value, 10)

    def test_invalid_duration(self):
        """Ungültige Versuchsdauern werden abgelehnt."""

        for value in (0, -1, float("inf"), float("-inf"), float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    motion.create_motions(5, value)

    def test_independent_motion_parameters(self):
        """Neue Versuchsparameter verändern das Standardmodell nicht."""

        motions = motion.create_motions(5, 10)
        motions["uniform"]["v0"] = 99

        self.assertEqual(
            motion.MOTIONS["uniform"]["v0"], 5
        )
        self.assertEqual(
            motion.create_motions(5, 10)["uniform"]["v0"], 5
        )



if __name__ == "__main__":
    unittest.main()
