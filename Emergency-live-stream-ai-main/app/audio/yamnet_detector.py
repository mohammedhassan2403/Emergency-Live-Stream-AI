import os
import csv
import numpy as np
import tensorflow_hub as hub

from app.config import EMERGENCY_AUDIO_CLASSES, AUDIO_EMERGENCY_THRESHOLD

# =========================
# Load YAMNet model (ONCE)
# =========================
print("Loading YAMNet model...")
yamnet_model = hub.load("https://tfhub.dev/google/yamnet/1")
print("YAMNet model loaded")

# =========================
# Load YAMNet class map
# =========================
BASE_DIR = os.path.dirname(__file__)
CLASS_MAP_PATH = os.path.join(
    BASE_DIR, "..", "..", "models", "yamnet", "yamnet_class_map.csv"
)

class_names = []

with open(CLASS_MAP_PATH, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if len(row) >= 3:
            class_names.append(row[2])

print(f"Loaded {len(class_names)} YAMNet classes")

# =========================
# Sound detection function
# =========================
def detect_emergency_audio(audio_data: np.ndarray):
    if audio_data is None or len(audio_data) == 0:
        return {
            "is_emergency": False,
            "label": None,
            "confidence": None
        }

    audio_data = audio_data.astype(np.float32)

    # 🔥 THIS LINE NEEDS yamnet_model
    scores, _, _ = yamnet_model(audio_data)
    mean_scores = np.mean(scores, axis=0)

    # Get top sound (not only emergency)
    top_index = np.argmax(mean_scores)
    top_label = class_names[top_index]
    top_score = float(mean_scores[top_index])

    return {
        "is_emergency": top_label in EMERGENCY_AUDIO_CLASSES
                        and top_score >= AUDIO_EMERGENCY_THRESHOLD,
        "label": top_label,
        "confidence": round(top_score, 3)
    }

