import cv2
from flask import Flask, Response
 
app = Flask(__name__)
camera = cv2.VideoCapture(0)
 
 
def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break
 
        _, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()
 
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
        )
 
 
@app.route("/video")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )
 
 
def start_server():
    print("📡 Live stream server started", flush=True)
    print("📺 Stream URL: http://127.0.0.1:5000/video", flush=True)
 
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    ) 