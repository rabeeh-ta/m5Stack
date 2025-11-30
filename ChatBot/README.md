# ChatBot - M5Stack Audio Recording & Upload

M5Stack project that records audio and uploads it to a FastAPI server.

## Features

- Press Button A to start recording
- Speak your message
- Press Button A again to stop recording and upload to server
- Audio is recorded as WAV file and sent to API endpoint

## Setup

1. Update WiFi credentials in `main.py`:
```python
WIFI_SSID = "YOUR_WIFI_SSID"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"
```

2. Update API endpoint in `main.py`:
```python
API_BASE_URL = "http://YOUR_SERVER_IP:8000"  # Change to your server IP
```

3. Deploy to device:
```bash
make deploy
```

## Usage

1. Device connects to WiFi on startup
2. Press Button A to start recording
3. Speak your message
4. Press Button A again to stop and upload
5. Wait for "Uploaded! Success" message

## Requirements

- M5Stack AtomS3R with Atomic Echo Base
- WiFi connection
- FastAPI server running (see m5Server project)

## File Structure

- `main.py` - Main application code
- `utils.py` - WiFi and API utility functions
- `Makefile` - Deployment commands

