import unittest
from src.postprocessing import convert_numbers, correct_spelling

class TestPostProcessing(unittest.TestCase):

    def test_convert_numbers(self):
        self.assertEqual(convert_numbers("one hundred and twenty"), 120)
        self.assertEqual(convert_numbers("forty-two"), 42)
        self.assertEqual(convert_numbers("three thousand"), 3000)
        self.assertEqual(convert_numbers("two point five"), 2.5)
        self.assertEqual(convert_numbers("zero"), 0)

    def test_correct_spelling(self):
        self.assertEqual(correct_spelling("aspirin"), "aspirin")
        self.assertEqual(correct_spelling("acetaminophen"), "acetaminophen")
        self.assertEqual(correct_spelling("ibuprofen"), "ibuprofen")
        self.assertEqual(correct_spelling("amoxicillin"), "amoxicillin")
        self.assertEqual(correct_spelling("penicillin"), "penicillin")

if __name__ == '__main__':
    unittest.main()