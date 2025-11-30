from hardware import I2C, Pin
from base import AtomicEchoBase
from config import (
    I2C_SCL_PIN, I2C_SDA_PIN, I2C_FREQ,
    ECHO_BASE_ADDRESS, I2S_PORT, SAMPLE_RATE,
    I2S_SCK, I2S_WS, I2S_DI, I2S_DO
)

def init_hardware():
    """
    Initialize I2C and Echo Base hardware
    Matches the official example from:
    https://uiflow-micropython.readthedocs.io/en/latest/base/echo.html#micropython-example
    """
    # Initialize I2C for AtomS3R (exactly as per documentation)
    # Documentation: I2C(1, scl=Pin(39), sda=Pin(38), freq=100000)
    i2c1 = I2C(1, scl=Pin(I2C_SCL_PIN), sda=Pin(I2C_SDA_PIN), freq=I2C_FREQ)
    
    # Initialize Echo Base (exactly as per documentation)
    # Documentation: AtomicEchoBase(i2c1, 0x18, 1, 16000, 8, 6, 7, 5)
    # Parameters: i2c, address, i2s_port, sample_rate, i2s_sck, i2s_ws, i2s_di, i2s_do
    try:
        base_echo = AtomicEchoBase(
            i2c1, 
            ECHO_BASE_ADDRESS,  # 0x18
            I2S_PORT,           # 1
            SAMPLE_RATE,        # 16000
            I2S_SCK,            # 8
            I2S_WS,             # 6
            I2S_DI,             # 7
            I2S_DO              # 5
        )
        print("Atomic Echo Base initialized successfully")
        print(f"Configuration matches documentation example")
        return i2c1, base_echo
    except OSError as e:
        print(f"Error initializing Atomic Echo Base: {e}")
        print("=" * 50)
        print("TROUBLESHOOTING:")
        print("1. Ensure Atomic Echo Base is physically connected to AtomS3R")
        print("2. Check I2C connection (pins should be properly seated)")
        print("3. Verify the base is getting power (LED should be on)")
        print(f"4. I2C Address: 0x{ECHO_BASE_ADDRESS:02X} (should be 0x18)")
        print(f"5. I2C Pins: SCL={I2C_SCL_PIN}, SDA={I2C_SDA_PIN}")
        print(f"6. I2S Pins: SCK={I2S_SCK}, WS={I2S_WS}, DI={I2S_DI}, DO={I2S_DO}")
        print("=" * 50)
        raise  # Re-raise the error so caller can handle it

