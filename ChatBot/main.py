import M5
from M5 import *
import time
from config import WIFI_SSID, WIFI_PASSWORD
from utils import connect_wifi
from hardware_init import init_hardware
from recorder import init_recorder, start_recording, get_recording_state
from speaker import init_speaker, set_volume
from audio_handler import handle_upload
from display_utils import show_initializing, show_connecting_wifi, show_ready

def setup():
    # Initialize M5 first (as per documentation example)
    M5.begin()
    # Small delay to ensure system is ready
    time.sleep(0.1)
    
    show_initializing()
    
    hardware_available = False
    try:
        # Initialize hardware (matches documentation exactly)
        # Documentation: https://uiflow-micropython.readthedocs.io/en/latest/base/echo.html#micropython-example
        i2c1, base_echo = init_hardware()
        
        # Initialize recorder with echo base
        init_recorder(base_echo)
        
        # Initialize speaker with echo base
        init_speaker(base_echo)
        
        # Set initial volume (70% - comfortable listening level)
        set_volume(70)
        
        hardware_available = True
        print("Hardware initialized successfully")
        print("Microphone and speaker ready")
    except OSError as e:
        from display_utils import show_error
        print(f"Hardware initialization failed: {e}")
        print("Please connect the Atomic Echo Base to your AtomS3R")
        print("The device will continue but recording and playback will not work")
        # Initialize recorder and speaker with None so they know hardware is not available
        init_recorder(None)
        init_speaker(None)
        hardware_available = False
    
    show_connecting_wifi()
    
    # Connect to WiFi
    connect_wifi(WIFI_SSID, WIFI_PASSWORD)
    
    if hardware_available:
        show_ready()
    else:
        from display_utils import show_error
        M5.Display.clear()
        M5.Display.setCursor(10, 10)
        M5.Display.print("Ready (No Echo Base)")
        M5.Display.setCursor(10, 30)
        M5.Display.print("Recording disabled")

def loop():
    M5.update()
    
    if M5.BtnA.wasPressed():
        if not get_recording_state():
            # Start recording
            start_recording()
        else:
            # Stop recording and upload
            handle_upload()

def run():
    setup()
    while True:
        loop()

