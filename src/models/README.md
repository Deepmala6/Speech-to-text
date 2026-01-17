# README for the Lightweight Vosk Model

This directory contains information about the lightweight Vosk model used in the medical prescription Speech-to-Text system.

## Model Overview

The Vosk model is a lightweight speech recognition engine that provides accurate transcription capabilities for various languages and domains, including medical terminology. This model is specifically tailored for recognizing medical prescriptions and related vocabulary.

## Downloading the Model

To use the Vosk model in this project, you need to download the appropriate model files. You can do this by running the provided shell script:

```bash
bash ../scripts/download_vosk_model.sh
```

This script will automatically download the necessary model files and place them in the correct directory.

## Setting Up the Model

After downloading the model, ensure that the model path is correctly specified in the `src/config.py` file. The application will reference this path when initializing the Vosk speech recognition engine.

## Usage

Once the model is set up, you can run the application using the entry point located in `src/main.py`. The application will capture audio input and convert it to text using the Vosk model, applying medical vocabulary biasing for improved accuracy.

For further details on how to use the application, refer to the main `README.md` file located in the root directory of the project.