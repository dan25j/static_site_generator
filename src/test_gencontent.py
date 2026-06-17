import unittest
from gencontent import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(extract_title("# Hello"), "Hello")
    
    def test_with_whitespace(self):
        self.assertEqual(extract_title("#   Title With Spaces   "), "Title With Spaces")

    def test_no_h1(self):
        with self.assertRaises(Exception):
            extract_title("No header here")
            
    def test_wrong_header(self):
        with self.assertRaises(Exception):
            extract_title("## Secondary Header")


if __name__ == "__main__":
    unittest.main()
