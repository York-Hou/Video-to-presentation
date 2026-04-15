import unittest
import os
import sys

# Ensure the project root is in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from source_code.slide_text_recognizer import MockRecognizer
from source_code.slide import Slide

class TestRecognizer(unittest.TestCase):
    def setUp(self):
        self.recognizer = MockRecognizer()

    def test_recognize_returns_slide(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertIsInstance(result, Slide)

    def test_recognize_title_not_empty(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertTrue(len(result.title) > 0)

    def test_recognize_content_not_empty(self):
        result = self.recognizer.recognize("frame", (10, 10, 100, 100))
        self.assertTrue(len(result.content) > 0)

if __name__ == "__main__":
    unittest.main()