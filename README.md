# Medical Prescription Speech-to-Text System

This project implements a lightweight offline Speech-to-Text system specifically designed for medical prescriptions using the Vosk speech recognition engine. The system captures audio input, processes it, and converts it into text, facilitating the transcription of medical prescriptions.

## Project Structure

```
med-prescription-stt
├── src
│   ├── main.py                # Entry point of the application
│   ├── recognizer.py          # Speech recognition logic
│   ├── postprocessing.py       # Text post-processing functions
│   ├── config.py              # Configuration settings
│   ├── models
│   │   └── README.md          # Documentation for the Vosk model
│   ├── grammars
│   │   ├── drug_terminology.txt # Medical terms for vocabulary biasing
│   │   └── prescription_patterns.yml # Grammar patterns for prescriptions
│   └── utils
│       ├── audio.py           # Audio preprocessing functions
│       └── logger.py          # Logging utility
├── tests
│   ├── test_recognizer.py     # Unit tests for the Recognizer class
│   └── test_postprocessing.py  # Unit tests for post-processing functions
├── scripts
│   └── download_vosk_model.sh  # Script to download the Vosk model
├── configs
│   └── settings.yaml          # Application configuration settings
├── requirements.txt           # Python dependencies
├── pyproject.toml             # Project metadata and dependencies
├── .gitignore                 # Files to ignore in version control
└── README.md                  # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd med-prescription-stt
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Download the Vosk model using the provided script:
   ```
   bash scripts/download_vosk_model.sh
   ```

## Usage

To run the application, execute the following command:
```
python src/main.py
```

This will start the speech recognition process, allowing you to dictate medical prescriptions.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.