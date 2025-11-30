from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import os
from pathlib import Path

app = FastAPI(title="M5Stack Audio Server")

# Create uploads directory if it doesn't exist
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
async def root():
    return {"message": "M5Stack Audio Server", "status": "running"}

@app.post("/black")
async def upload_audio(file: UploadFile = File(...)):
    """
    Upload audio file endpoint
    Accepts WAV files and saves them to the uploads folder
    """
    try:
        # Generate unique filename with timestamp
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Use original filename or generate one
        if file.filename:
            filename = file.filename
            # Add timestamp if no extension
            if not filename.endswith('.wav'):
                filename = f"recording_{timestamp}.wav"
        else:
            filename = f"recording_{timestamp}.wav"
        
        # Create file path
        file_path = UPLOAD_DIR / filename
        
        # Save the file
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
        
        print(f"Received file: {filename}, size: {len(content)} bytes")
        
        return JSONResponse(
            status_code=200,
            content={
                "message": "File uploaded successfully",
                "filename": filename,
                "size": len(content),
                "path": str(file_path)
            }
        )
    
    except Exception as e:
        print(f"Upload error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to upload file: {str(e)}"}
        )

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

