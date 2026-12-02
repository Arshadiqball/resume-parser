import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import resume_parser as m
class T(unittest.TestCase):
    def test_parse(self):
        got = m.parse("""name: sample-name
title: sample-title
skills: sample-skills""")
        self.assertEqual(got["name"], "sample-name")
        self.assertEqual(len(got), 3)
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.parse("name: only")
    def test_blank_value(self):
        with self.assertRaises(ValueError):
            m.parse("name: ")
