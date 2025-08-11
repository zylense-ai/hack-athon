import os
import whisperx
from googletrans import Translator
from whisperx.diarize import DiarizationPipeline

# ---------- SETTINGS ----------
DEVICE = "cpu"  # ✅ Force CPU mode to avoid CUDA error
AUDIO_FILE = "Two_People_Speaking__Unpacking_the_Power_of_Scant_Information.m4a"  # Accepts mp3, wav, m4a, flac, etc.
TARGET_LANG = input("Enter target translation language code (e.g., 'es' for Spanish, 'fr' for French, 'de' for German). See https://py-googletrans.readthedocs.io/en/latest/#googletrans-languages for more: ")
OUTPUT_FILE = "output.txt"
# ------------------------------

# 🔹 Check audio file exists
if not os.path.exists(AUDIO_FILE):
    raise FileNotFoundError(f"❌ File '{AUDIO_FILE}' not found.")

# 🔹 Load WhisperX model (force float32/int8 for CPU compatibility)
print("🔹 Loading WhisperX model...")
model = whisperx.load_model("base", DEVICE, compute_type="int8")  # ✅ changed

# 🔹 Transcribe audio
print("🔹 Transcribing...")
asr_result = model.transcribe(AUDIO_FILE)

# 🔹 Perform speaker diarization (PyTorch-based backend, no TensorFlow)
print("🔹 Diarizing speakers...")
diar_model = DiarizationPipeline(
    use_auth_token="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",
    device=DEVICE,
)
diar_segments = diar_model(AUDIO_FILE)

# 🔹 Assign speaker labels
final_result = whisperx.assign_word_speakers(diar_segments, asr_result)

# 🔹 Setup translator
translator = Translator()

# 🔹 Output results
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    print("\n===== TRANSCRIPTION WITH TRANSLATION =====\n")
    for seg in final_result["segments"]:
        speaker = seg.get("speaker", "Speaker_?")
        text = seg["text"].strip()
        if text:
            translated = translator.translate(text, dest=TARGET_LANG).text
            line = f"[{seg['start']:.1f}-{seg['end']:.1f}] {speaker}: {text} → {translated}"
            print(line)
            f.write(line + "\n")

print(f"\n✅ Done! Output saved to: {OUTPUT_FILE}")
