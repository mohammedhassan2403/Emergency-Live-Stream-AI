import cv2
from app.video.fall_detector import detect_fall

cap = cv2.VideoCapture(0)

print("Video fall detection started. Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if detect_fall(frame):
        print(" FALL DETECTED!")
        break

    cv2.imshow("Fall Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
