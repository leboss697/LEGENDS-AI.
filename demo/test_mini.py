import tempfile
import unittest
from pathlib import Path

from legends_ai_mini import LegendsBrain


class LegendsMiniTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.brain = LegendsBrain(Path(self.temp.name) / "test.sqlite3")

    def tearDown(self):
        self.brain.close()
        self.temp.cleanup()

    def test_remember_and_recall(self):
        self.brain.remember("Paris", "est la capitale de", "la France")
        results = self.brain.recall("capitale France")
        self.assertTrue(any("Paris" in result for result in results))

    def test_association_strength_increases(self):
        first = self.brain.associate("cerveau", "neurone")
        second = self.brain.associate("cerveau", "neurone")
        self.assertGreater(second, first)

    def test_taught_answer_is_recalled(self):
        self.brain.teach_answer("Salut", "Bonjour !")
        self.assertEqual(self.brain.respond("Salut"), "Bonjour !")

    def test_memory_persists_after_reopen(self):
        self.brain.remember("Terre", "est une", "planète")
        self.brain.close()
        self.brain = LegendsBrain(Path(self.temp.name) / "test.sqlite3")
        self.assertEqual(self.brain.summary()[0], 1)


if __name__ == "__main__":
    unittest.main()
