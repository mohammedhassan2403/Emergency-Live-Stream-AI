import time
 
from app.audio.yamnet_detector import detect_emergency_audio
from app.audio.audio_stream import record_audio
from app.streaming.stream_manager import start_live_stream
 
 
class EmergencyTriggerEngine:
    def __init__(self):
        self.emergency_active = False
 
    def start_monitoring(self):
        print(" Emergency monitoring started...")
        print("Listening for emergency sounds...\n")
 
        while True:
            audio_data = record_audio()
            emergency, sound_class, probability = detect_emergency_audio(audio_data)
 
            if emergency and not self.emergency_active:
                self.emergency_active = True
                print("\n EMERGENCY TRIGGERED ")
                print(f"Detected Sound: {sound_class}")
                print(f"Confidence: {probability:.2f}\n")
 
                self.handle_emergency()
 
            time.sleep(0.2)  # prevent CPU overload
 
    def handle_emergency(self):
        print(" Starting live streaming...")
        start_live_stream()