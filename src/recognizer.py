import os
import json
import numpy as np

try:
    from vosk import Model, KaldiRecognizer
except ImportError:
    raise ImportError("Vosk not installed. Run: pip install vosk")

from .config import AUDIO_SAMPLE_RATE

class Recognizer:
    def __init__(self, model_path):
        """Initialize Vosk recognizer."""
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")
        
        print(f"Loading model from: {model_path}")
        self.model = Model(model_path)
        self.sample_rate = AUDIO_SAMPLE_RATE
        self.recognizer = KaldiRecognizer(self.model, self.sample_rate)
    
    def recognize(self, audio_data):
        """Recognize speech from numpy array."""
        if audio_data.dtype == np.float32:
            audio_data = (audio_data * 32767).astype(np.int16)
        
        audio_bytes = audio_data.flatten().tobytes()
        
        if self.recognizer.AcceptWaveform(audio_bytes):
            result = self.recognizer.Result()
        else:
            result = self.recognizer.PartialResult()
        
        try:
            j = json.loads(result)
            return j.get("result", j.get("partial", ""))
        except:
            return ""