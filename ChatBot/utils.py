import network
import requests2

def connect_wifi(ssid, password):
    """
    Connect to WiFi network
    ssid: WiFi network name
    password: WiFi password
    """
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    
    if not wlan.isconnected():
        print('Connecting to WiFi...')
        wlan.connect(ssid, password)
        
        # Wait for connection
        while not wlan.isconnected():
            pass
    
    print('WiFi connected!')
    print('Network config:', wlan.ifconfig())
    return wlan

def upload_audio_file(api_url, file_path, filename="recording.wav"):
    """
    Upload audio file to API endpoint using multipart/form-data
    api_url: Full API URL (e.g., "http://192.168.1.100:8000/black")
    file_path: Path to the WAV file on device
    filename: Name for the file in the request
    Returns: Response object
    """
    try:
        # Read the file
        with open(file_path, "rb") as f:
            file_data = f.read()
        
        # Construct multipart/form-data manually
        boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
        crlf = "\r\n"
        
        # Build multipart body
        body = b""
        body += f"--{boundary}{crlf}".encode()
        body += f'Content-Disposition: form-data; name="file"; filename="{filename}"{crlf}'.encode()
        body += f"Content-Type: audio/wav{crlf}{crlf}".encode()
        body += file_data
        body += f"{crlf}--{boundary}--{crlf}".encode()
        
        # Send request
        response = requests2.post(
            api_url,
            data=body,
            headers={
                'Content-Type': f'multipart/form-data; boundary={boundary}',
                'Content-Length': str(len(body))
            }
        )
        
        return response
    except Exception as e:
        print(f"Upload error: {e}")
        return None

