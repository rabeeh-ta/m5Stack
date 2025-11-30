# M5Stack Audio Server

FastAPI server for receiving audio files from M5Stack devices.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

The server will run on `http://localhost:8000`

## API Endpoints

### POST /black
Upload audio file (WAV format)

**Request:**
- Content-Type: multipart/form-data
- Body: file (WAV audio file)

**Response:**
```json
{
  "message": "File uploaded successfully",
  "filename": "recording.wav",
  "size": 12345,
  "path": "uploads/recording.wav"
}
```

### GET /health
Health check endpoint

### GET /
Root endpoint - server info

## Uploaded Files

Audio files are saved in the `uploads/` directory.

