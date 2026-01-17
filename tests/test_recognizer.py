import unittest
from src.recognizer import Recognizer

class TestRecognizer(unittest.TestCase):

    def setUp(self):
        self.recognizer = Recognizer()

    def test_initialize_model(self):
        self.assertIsNotNone(self.recognizer.model)

    def test_process_audio(self):
        # Assuming we have a test audio file for this purpose
        test_audio_path = "tests/test_audio.wav"
        result = self.recognizer.process_audio(test_audio_path)
        self.assertIsInstance(result, str)

    def test_speech_to_text(self):
        test_audio_path = "tests/test_audio.wav"
        text = self.recognizer.speech_to_text(test_audio_path)
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

if __name__ == '__main__':
    unittest.main()