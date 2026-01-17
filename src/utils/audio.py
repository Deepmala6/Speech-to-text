def convert_to_mono(audio_data):
    # Function to convert audio data to mono
    if audio_data.ndim == 2:
        return audio_data.mean(axis=1)
    return audio_data

def resample_audio(audio_data, original_sample_rate, target_sample_rate):
    # Function to resample audio data to a target sample rate
    import librosa
    return librosa.resample(audio_data, orig_sr=original_sample_rate, target_sr=target_sample_rate)

def normalize_audio(audio_data):
    # Function to normalize audio levels
    return audio_data / max(abs(audio_data)) if max(abs(audio_data)) != 0 else audio_data