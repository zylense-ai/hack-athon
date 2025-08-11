from flask import Flask, request, render_template, send_from_directory, jsonify
import os
import whisperx
from googletrans import Translator
from whisperx.diarize import DiarizationPipeline
import tempfile
import shutil

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'mp3', 'wav', 'm4a', 'flac'}
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'audio_file' not in request.files:
        return "No audio file part"
    file = request.files['audio_file']
    if file.filename == '':
        return "No selected file"
    if file and allowed_file(file.filename):
        filename = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filename)
        return f"File uploaded successfully: {filename}"
    return "Invalid file type"

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    print("=== TRANSCRIPTION REQUEST RECEIVED ===")
    
    if 'audio_file' not in request.files:
        print("❌ No audio file in request")
        return jsonify({'error': 'No audio file provided'}), 400
    
    file = request.files['audio_file']
    target_lang = request.form.get('target_lang', 'en')
    
    print(f"📁 File: {file.filename}")
    print(f"🌍 Target language: {target_lang}")
    
    if file.filename == '':
        print("❌ No file selected")
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        print("❌ Invalid file type")
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        # Save uploaded file temporarily
        temp_dir = tempfile.mkdtemp()
        audio_path = os.path.join(temp_dir, file.filename)
        file.save(audio_path)
        print(f"✅ File saved to: {audio_path}")
        
        # Transcription settings
        DEVICE = "cpu"
        
        # Load WhisperX model
        print("🔹 Loading WhisperX model...")
        model = whisperx.load_model("base", DEVICE, compute_type="int8")
        print("✅ WhisperX model loaded")
        
        # Transcribe audio
        print("🔹 Transcribing...")
        asr_result = model.transcribe(audio_path)
        print("✅ Transcription complete")
        
        # Perform speaker diarization
        print("🔹 Diarizing speakers...")
        diar_model = DiarizationPipeline(
            use_auth_token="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",
            device=DEVICE,
        )
        diar_segments = diar_model(audio_path)
        print("✅ Diarization complete")
        
        # Assign speaker labels
        final_result = whisperx.assign_word_speakers(diar_segments, asr_result)
        print("✅ Speaker assignment complete")
        
        # Setup translator
        translator = Translator()
        
        # Process results
        segments = []
        print("🔹 Processing segments...")
        for seg in final_result["segments"]:
            speaker = seg.get("speaker", "Speaker_?")
            text = seg["text"].strip()
            if text:
                translated = translator.translate(text, dest=target_lang).text
                segments.append({
                    'start': round(seg['start'], 1),
                    'end': round(seg['end'], 1),
                    'speaker': speaker,
                    'text': text,
                    'translation': translated
                })
        
        print(f"✅ Processed {len(segments)} segments")
        
        # Clean up temporary files
        shutil.rmtree(temp_dir)
        print("✅ Cleanup complete")
        
        response_data = {
            'success': True,
            'segments': segments
        }
        print(f"📤 Sending response with {len(segments)} segments")
        return jsonify(response_data)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        # Clean up on error
        if 'temp_dir' in locals():
            shutil.rmtree(temp_dir)
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1', port=5000)