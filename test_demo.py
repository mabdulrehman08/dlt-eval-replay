import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from demo import replay


class ReplayTest(unittest.TestCase):
    def test_duplicate_batch_and_late_correction(self):
        with TemporaryDirectory() as directory:
            stages = replay(Path(directory))
        self.assertEqual(stages["initial"], [("a", False), ("b", True)])
        self.assertEqual(stages["replayed"], stages["initial"])
        self.assertEqual(stages["corrected"], [("a", True, True), ("b", True, None)])
