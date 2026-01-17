#!/bin/bash

# Download the lightweight Vosk model for speech recognition
MODEL_URL="https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
MODEL_DIR="models/vosk-model"

# Create the model directory if it doesn't exist
mkdir -p $MODEL_DIR

# Download the model
echo "Downloading Vosk model..."
curl -L $MODEL_URL -o "$MODEL_DIR/vosk-model.zip"

# Unzip the model
echo "Unzipping Vosk model..."
unzip "$MODEL_DIR/vosk-model.zip" -d $MODEL_DIR

# Clean up the zip file
rm "$MODEL_DIR/vosk-model.zip"

echo "Vosk model downloaded and set up successfully."