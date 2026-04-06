# =========================
# Audio Configuration
# =========================

AUDIO_SAMPLE_RATE = 16000
AUDIO_DURATION = 2  # seconds

# Emergency sound categories (YAMNet)
EMERGENCY_AUDIO_CLASSES = [
    "Scream",
    "Shout",
    "Crying",
    "Alarm",
    "Siren",
    "Gunshot",
    "Explosion"
]

# Confidence threshold (IMPORTANT)
AUDIO_EMERGENCY_THRESHOLD = 0.3
