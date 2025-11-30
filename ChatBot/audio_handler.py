import time
from config import RECORDING_FILE, API_ENDPOINT
from utils import upload_audio_file
from recorder import stop_recording
from speaker import play_confirmation_beep
from display_utils import show_stopping, show_uploading, show_upload_success, show_upload_error, show_ready

def handle_upload():
    """Stop recording and upload to API"""
    try:
        # Stop the recording
        if not stop_recording():
            return False
        
        show_stopping()
        
        show_uploading()
        
        # Upload the file
        response = upload_audio_file(API_ENDPOINT, RECORDING_FILE)
        
        if response and response.status_code == 200:
            show_upload_success()
            print("File uploaded successfully")
            result = response.json()
            print(f"Response: {result}")
            response.close()
            
            # Play confirmation beep
            play_confirmation_beep()
            
            # Wait before showing ready message
            time.sleep(2)
            show_ready()
            return True
        else:
            if response:
                show_upload_error(response.status_code)
                print(f"Upload failed: {response.status_code}")
                if hasattr(response, 'text'):
                    print(f"Response: {response.text}")
                response.close()
            else:
                show_upload_error()
                print("Upload failed: No response")
            
            # Wait before showing ready message
            time.sleep(2)
            show_ready()
            return False
        
    except Exception as e:
        print(f"Upload error: {e}")
        from display_utils import show_error
        show_error(str(e))
        time.sleep(2)
        show_ready()
        return False

