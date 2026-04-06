import threading

import time

from app.streaming.video_stream import start_server
 
 
def start_live_stream():

    print("🚀 Starting live video stream...", flush=True)
 
    stream_thread = threading.Thread(

        target=start_server,

        daemon=True

    )

    stream_thread.start()
 
    time.sleep(1)

    print("✅ Live streaming thread running", flush=True)
