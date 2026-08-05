import unittest
from projects.StaticWebTest.src.page_gen import extract_title

class TestHTMLNode(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# Tolkien Fan Club    \n![JRR Tolkien sitting](/images/tolkien.png)"
        text = "Tolkien Fan Club"
        self.assertEqual(text, extract_title(markdown))

    def test_extract_title_noheader(self):
        text = "Tolkien Fan Club      \n![JRR Tolkien sitting](/images/tolkien.png)"
        with self.assertRaises(Exception): extract_title(text)
