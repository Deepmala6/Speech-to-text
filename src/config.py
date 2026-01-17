import os
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parent

# Correct model path
VOSK_MODEL_PATH = str(SRC_ROOT / "models" / "vosk-model-small-en-us-0.15")

AUDIO_SAMPLE_RATE = 16000
AUDIO_CHANNELS = 1

DRUG_TERMINOLOGY_PATH = str(SRC_ROOT / "grammars" / "drug_terminology.txt")
PRESCRIPTION_PATTERNS_PATH = str(SRC_ROOT / "grammars" / "prescription_patterns.yml")