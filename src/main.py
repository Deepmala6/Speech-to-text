import os
import sys
import traceback
import sounddevice as sd
import numpy as np

from .config import VOSK_MODEL_PATH, AUDIO_SAMPLE_RATE
from .recognizer import Recognizer
from .postprocessing import post_process_text

def main():
    """Main entry point for medical prescription STT."""
    
    print("=" * 70)
    print("🏥 Medical Prescription Speech-to-Text System")
    print("=" * 70)
    print()
    
    model_path = VOSK_MODEL_PATH
    print(f"📂 Model path: {model_path}")
    print()
    
    if not os.path.exists(model_path):
        print("❌ ERROR: Model not found!")
        print(f"Expected: {model_path}")
        return 1
    
    print("✅ Model found!")
    print()
    
    try:
        print("🔧 Initializing recognizer...")
        recognizer = Recognizer(model_path=model_path)
        print("✅ Recognizer ready!")
        print()
        
        samplerate = AUDIO_SAMPLE_RATE
        duration = 10
        
        print(f"🎤 Recording for {duration} seconds...")
        print("   Speak your prescription now...")
        print()
        
        audio_data = sd.rec(
            int(samplerate * duration),
            samplerate=samplerate,
            channels=1,
            dtype='float32'
        )
        sd.wait()
        
        print("✅ Recording complete!")
        print()
        
        print("🔍 Converting speech to text...")
        recognized_text = recognizer.recognize(audio_data)
        
        if not recognized_text:
            print("❌ No speech detected.")
            return 1
        
        print(f"📝 Raw text: {recognized_text}")
        print()
        
        print("✨ Post-processing...")
        processed_text = post_process_text(recognized_text)
        
        print()
        print("=" * 70)
        print("✅ FINAL PRESCRIPTION:")
        print("=" * 70)
        print(processed_text)
        print("=" * 70)
        print()
        
        return 0
    
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())