import M5
from M5 import *
import time
from config import (
    RECORDING_FILE, SAMPLE_RATE, BITS, CHANNELS, MAX_RECORDING_DURATION
)
from display_utils import show_recording, show_stopping, show_uploading, show_error, show_ready
from speaker import play_tone

# Global state
is_recording = False
recording_start_time = 0
base_echo = None

def init_recorder(echo_base):
    """Initialize the recorder with echo base instance"""
    global base_echo
    base_echo = echo_base

def start_recording():
    """Start recording audio"""
    global is_recording, recording_start_time
    
    # Check if echo base is available
    if base_echo is None:
        print("Cannot record: Atomic Echo Base not connected")
        show_error("Echo Base not found")
        M5.Display.setCursor(10, 50)
        M5.Display.print("Connect Echo Base")
        return
    
    try:
        show_recording()
        
        # Play start beep (800Hz for 100ms)
        play_tone(800, 100)
        time.sleep(0.15)  # Small delay after beep
        
        # Start recording to WAV file with max duration
        base_echo.record_wav_file(
            RECORDING_FILE,
            rate=SAMPLE_RATE,
            bits=BITS,
            channel=CHANNELS,
            duration=MAX_RECORDING_DURATION
        )
        
        is_recording = True
        recording_start_time = time.ticks_ms()
        print("Recording started")
        
    except Exception as e:
        print(f"Recording error: {e}")
        show_error(str(e))
        is_recording = False

def stop_recording():
    """Stop the recording"""
    global is_recording, recording_start_time
    
    # Check if echo base is available
    if base_echo is None:
        print("Cannot stop recording: Atomic Echo Base not connected")
        is_recording = False
        recording_start_time = 0
        return False
    
    try:
        # Stop the recording
        base_echo.stop()
        is_recording = False
        recording_start_time = 0
        
        # Wait a moment for file to be written
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Stop recording error: {e}")
        is_recording = False
        recording_start_time = 0
        return False

def get_recording_state():
    """Get current recording state"""
    return is_recording

