import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('Readme\nREADME\nLICENSE\nReadme'), [['Readme', 'README']])

    def test_boundary(self):
        self.assertEqual(transform('é\né'), [['é', 'é']])

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='Readme\nREADME\nLICENSE\nReadme',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), [['Readme', 'README']])

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), [['Readme', 'README']])


if __name__ == "__main__":
    unittest.main()
