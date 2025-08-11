# AI Audio Transcription & Translation Web App

A beautiful web application that transcribes audio files, identifies speakers, and translates the content into multiple languages.

## Features

- 🎙️ **Audio Transcription**: Upload audio files (MP3, WAV, M4A, FLAC)
- 👥 **Speaker Diarization**: Automatically identify different speakers
- 🌍 **Multi-language Translation**: Translate to English, Hindi, Spanish, French, German
- 🎨 **Modern UI**: Beautiful glassmorphic design with animations
- ⚡ **Real-time Processing**: Live progress updates during transcription

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Hugging Face Token**:
   - Get your Hugging Face token from https://huggingface.co/settings/tokens
   - Replace the token in `web_app.py` line 58 with your own token

3. **Run the Application**:
   ```bash
   python web_app.py
   ```

4. **Access the Web App**:
   - Open your browser and go to `http://localhost:5000`
   - Upload an audio file and select your target language
   - Wait for the transcription and translation to complete

## File Structure

```
funding/
├── web_app.py          # Main Flask application
├── templates/
│   └── index.html      # Frontend interface
├── uploads/            # Uploaded audio files (auto-created)
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## How It Works

1. **Frontend**: The beautiful HTML interface allows users to drag & drop audio files
2. **Backend**: Flask server handles file uploads and processes them
3. **Transcription**: WhisperX transcribes the audio with high accuracy
4. **Diarization**: Pyannote identifies different speakers in the audio
5. **Translation**: Google Translate converts the text to the selected language
6. **Results**: Displayed in a clean, organized format with timestamps

## Supported Audio Formats

- MP3
- WAV
- M4A
- FLAC

## Supported Languages

- English (en)
- Hindi (hi)
- Spanish (es)
- French (fr)
- German (de)

## Technical Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **AI Models**: WhisperX, Pyannote.audio
- **Translation**: Google Translate API
- **Styling**: Custom CSS with glassmorphism effects

## Notes

- The application runs on CPU by default for compatibility
- Processing time depends on audio length and complexity
- Temporary files are automatically cleaned up after processing
- Make sure you have sufficient disk space for audio processing




