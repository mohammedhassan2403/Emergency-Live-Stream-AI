print("STEP 1: Python started")

from app.audio.yamnet_detector import yamnet_model
print("STEP 2: YAMNet loaded")

from app.audio.audio_stream import record_audio
print("STEP 3: Audio module loaded")

audio = record_audio()
print("STEP 4: Audio recorded successfully")
