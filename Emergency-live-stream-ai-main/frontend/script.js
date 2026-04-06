const video = document.getElementById("video");
const statusBox = document.getElementById("status");

let mediaRecorder;
let recordedChunks = [];
let isRecording = false;

// Access camera + microphone
navigator.mediaDevices.getUserMedia({ video: true, audio: true })
  .then(stream => {

    // Show camera feed
    video.srcObject = stream;

    // 🎥 Setup AUDIO + VIDEO recorder
    mediaRecorder = new MediaRecorder(stream, {
      mimeType: "video/webm; codecs=vp8,opus"
    });

    mediaRecorder.ondataavailable = (event) => {
      if (event.data.size > 0) {
        recordedChunks.push(event.data);
      }
    };

    mediaRecorder.onstop = () => {
      const blob = new Blob(recordedChunks, { type: "video/webm" });
      recordedChunks = [];

      // Auto-download recording
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "emergency_recording.webm";
      document.body.appendChild(a);
      a.click();
      URL.revokeObjectURL(url);
    };

    // Connect to backend WebSocket
    const ws = new WebSocket("ws://localhost:8000/ws");

    ws.onopen = () => {
      statusBox.innerText = "🎧 Listening...";
      statusBox.style.color = "black";
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      // Always show detected sound
      if (data.label) {
        statusBox.innerText = `🎧 Sound: ${data.label} (${data.confidence}%)`;

        // Confidence-based color
        if (data.confidence >= 70) {
          statusBox.style.color = "green";

          // 🔴 AUTO START RECORDING ON EMERGENCY
          if (!isRecording) {
            startRecording();
          }

        } else if (data.confidence >= 40) {
          statusBox.style.color = "orange";
        } else {
          statusBox.style.color = "gray";
        }
      }
    };

    ws.onclose = () => {
      statusBox.innerText = "❌ Connection closed";
      statusBox.style.color = "gray";
    };
  })
  .catch(() => {
    statusBox.innerText = "❌ Camera or microphone permission denied";
    statusBox.style.color = "gray";
  });


// ▶️ Start recording
function startRecording() {
  recordedChunks = [];
  mediaRecorder.start();
  isRecording = true;
  console.log("🔴 Recording started");
}

// ⏹️ Stop recording
function stopRecording() {
  if (mediaRecorder && isRecording) {
    mediaRecorder.stop();
    isRecording = false;
    console.log("⏹️ Recording stopped");
  }
}
