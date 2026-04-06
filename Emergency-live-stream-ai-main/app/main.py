from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json

from app.audio.yamnet_detector import detect_emergency_audio
from app.audio.audio_stream import record_audio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ Frontend connected")

    try:
        while True:
            # 🎤 Record audio
            audio = record_audio()

            # 🔍 Detect sound
            result = detect_emergency_audio(audio)

            # 🔁 If no sound detected, send idle state
            if not result["label"]:
                await websocket.send_text(json.dumps({
                    "label": "Listening...",
                    "confidence": 0
                }))
            else:
                await websocket.send_text(json.dumps({
                    "label": result["label"],
                    "confidence": int(result["confidence"] * 100)
                }))

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        print("❌ Frontend disconnected")

    except Exception as e:
        print("🔥 WebSocket error:", e)
