"""
Speaker/Playback functionality for Atomic Echo Base
Handles audio playback with error handling
"""
import time
from config import SAMPLE_RATE, BITS, CHANNELS
from base import AtomicEchoBase

# Global state
base_echo = None

def init_speaker(echo_base):
    """Initialize the speaker with echo base instance"""
    global base_echo
    base_echo = echo_base

def set_volume(volume):
    """
    Set speaker volume (0-100)
    """
    global base_echo
    if base_echo is None:
        print("Cannot set volume: Atomic Echo Base not connected")
        return False
    
    try:
        base_echo.set_volume(volume)
        print(f"Volume set to {volume}")
        return True
    except Exception as e:
        print(f"Set volume error: {e}")
        return False

def play_tone(frequency, duration_ms):
    """
    Play a tone at specified frequency for duration
    Args:
        frequency: Frequency in Hz
        duration_ms: Duration in milliseconds
    Returns:
        True if successful, False otherwise
    """
    global base_echo
    if base_echo is None:
        print("Cannot play tone: Atomic Echo Base not connected")
        return False
    
    try:
        base_echo.tone(frequency, duration_ms)
        return True
    except Exception as e:
        print(f"Play tone error: {e}")
        return False

def play_raw_audio(pcm_data, sample_rate=None, bits=None, channels=None, duration_ms=-1):
    """
    Play raw PCM audio data
    Args:
        pcm_data: Bytearray of PCM audio data
        sample_rate: Sample rate (defaults to config SAMPLE_RATE)
        bits: Bit depth (defaults to config BITS)
        channels: Channel mode - use AtomicEchoBase.MONO or AtomicEchoBase.STEREO
        duration_ms: Duration in ms (-1 for full buffer)
    Returns:
        True if successful, False otherwise
    """
    global base_echo
    if base_echo is None:
        print("Cannot play audio: Atomic Echo Base not connected")
        return False
    
    if not pcm_data or len(pcm_data) == 0:
        print("No audio data to play")
        return False
    
    try:
        # Use config defaults if not specified
        rate = sample_rate if sample_rate else SAMPLE_RATE
        bit_depth = bits if bits else BITS
        channel_mode = channels if channels else (AtomicEchoBase.STEREO if CHANNELS == 2 else AtomicEchoBase.MONO)
        
        # play_raw uses positional arguments: (buf, rate, bits, channel, duration)
        base_echo.play_raw(pcm_data, rate, bit_depth, channel_mode, duration_ms)
        return True
    except Exception as e:
        print(f"Play raw audio error: {e}")
        return False

def play_wav_file(file_path):
    """
    Play a WAV file
    Args:
        file_path: Path to WAV file
    Returns:
        True if successful, False otherwise
    """
    global base_echo
    if base_echo is None:
        print("Cannot play WAV: Atomic Echo Base not connected")
        return False
    
    try:
        # Check if file exists
        try:
            with open(file_path, 'rb') as f:
                pass
        except:
            print(f"WAV file not found: {file_path}")
            return False
        
        base_echo.play_wav_file(file_path)
        return True
    except Exception as e:
        print(f"Play WAV file error: {e}")
        return False

def stop_playback():
    """
    Stop any ongoing playback
    """
    global base_echo
    if base_echo is None:
        return False
    
    try:
        base_echo.stop()
        return True
    except Exception as e:
        print(f"Stop playback error: {e}")
        return False

def play_confirmation_beep():
    """
    Play a simple confirmation beep (1000Hz for 200ms)
    """
    return play_tone(1000, 200)

def play_recorded_buffer():
    """
    Play the recorded PCM buffer from the echo base
    Returns:
        True if successful, False otherwise
    """
    global base_echo
    if base_echo is None:
        print("Cannot play recorded buffer: Atomic Echo Base not connected")
        return False
    
    try:
        if not hasattr(base_echo, 'pcm_buffer') or not base_echo.pcm_buffer:
            print("No recorded buffer available")
            return False
        
        buffer_size = len(base_echo.pcm_buffer)
        if buffer_size == 0:
            print("Recorded buffer is empty")
            return False
        
        print(f"Playing recorded buffer ({buffer_size} bytes)")
        return play_raw_audio(
            base_echo.pcm_buffer,
            SAMPLE_RATE,
            BITS,
            AtomicEchoBase.STEREO if CHANNELS == 2 else AtomicEchoBase.MONO,
            -1  # Play full buffer
        )
    except Exception as e:
        print(f"Play recorded buffer error: {e}")
        return False

