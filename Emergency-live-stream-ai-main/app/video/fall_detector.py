import cv2
import mediapipe as mp
import numpy as np
import time

# MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5,
                    min_tracking_confidence=0.5)

# Thresholds
FALL_TIME_THRESHOLD = 0.7   # seconds
VERTICAL_DROP_THRESHOLD = 0.25  # normalized

prev_hip_y = None
fall_start_time = None


def detect_fall(frame):
    """
    Detects fall from video frame.
    Returns: True if fall detected else False
    """
    global prev_hip_y, fall_start_time

    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = pose.process(image_rgb)

    if not result.pose_landmarks:
        return False

    landmarks = result.pose_landmarks.landmark

    left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP]
    right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP]

    hip_y = (left_hip.y + right_hip.y) / 2  # normalized

    if prev_hip_y is None:
        prev_hip_y = hip_y
        return False

    vertical_drop = hip_y - prev_hip_y

    if vertical_drop > VERTICAL_DROP_THRESHOLD:
        if fall_start_time is None:
            fall_start_time = time.time()
        elif time.time() - fall_start_time > FALL_TIME_THRESHOLD:
            return True
    else:
        fall_start_time = None

    prev_hip_y = hip_y
    return False
