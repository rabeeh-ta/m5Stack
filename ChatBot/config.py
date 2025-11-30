# Configuration settings

# WiFi credentials
WIFI_SSID = "BL"
WIFI_PASSWORD = "blablabla"

# API endpoint - UPDATE THIS with your server IP
API_BASE_URL = "https://d206b6e8801a.ngrok-free.app"  # Change to your server IP
API_ENDPOINT = f"{API_BASE_URL}/black"

# Recording settings
RECORDING_FILE = "/flash/recording.wav"
SAMPLE_RATE = 16000
BITS = 16
CHANNELS = 2  # Stereo
MAX_RECORDING_DURATION = 30000  # 30 seconds max (safety limit)

# Hardware settings for AtomS3R
I2C_SCL_PIN = 39
I2C_SDA_PIN = 38
I2C_FREQ = 100000
ECHO_BASE_ADDRESS = 0x18
I2S_PORT = 1
I2S_SCK = 8
I2S_WS = 6
I2S_DI = 7
I2S_DO = 5

