import M5

def show_initializing():
    """Show initializing message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Initializing...")

def show_connecting_wifi():
    """Show WiFi connecting message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Connecting WiFi...")

def show_ready():
    """Show ready message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Ready!")
    M5.Display.setCursor(10, 30)
    M5.Display.print("Press BtnA to")
    M5.Display.setCursor(10, 50)
    M5.Display.print("start recording")

def show_recording():
    """Show recording message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Recording...")
    M5.Display.setCursor(10, 30)
    M5.Display.print("Press BtnA to stop")

def show_stopping():
    """Show stopping message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Stopping...")

def show_uploading():
    """Show uploading message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Uploading...")

def show_upload_success():
    """Show upload success message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Uploaded!")
    M5.Display.setCursor(10, 30)
    M5.Display.print("Success")

def show_upload_error(status_code=None):
    """Show upload error message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    if status_code:
        M5.Display.print(f"Error: {status_code}")
    else:
        M5.Display.print("Upload failed")

def show_error(message):
    """Show error message"""
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print(f"Error: {message}")

