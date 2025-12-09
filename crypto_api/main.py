import M5
from utils import connect_wifi, get_crypto_listings

# WiFi credentials
WIFI_SSID = "BL"
WIFI_PASSWORD = ""

# CoinMarketCap API key
API_KEY = ""

# Global variables
crypto_data = []
current_index = 0

def format_price(price):
    """Format price to readable string"""
    if price >= 1000:
        return f"${price:,.0f}"
    elif price >= 1:
        return f"${price:,.2f}"
    else:
        return f"${price:.4f}"

def format_market_cap_billions(market_cap):
    """Format market cap in billions"""
    billions = market_cap / 1_000_000_000
    return f"${billions:.2f}B"

def display_crypto(index):
    """Display cryptocurrency information on screen"""
    if not crypto_data or index >= len(crypto_data):
        return
    
    crypto = crypto_data[index]
    M5.Display.clear()
    
    # Get data
    rank = crypto.get('cmc_rank', 0)
    name = crypto.get('name', 'Unknown')
    symbol = crypto.get('symbol', '')
    quote = crypto.get('quote', {}).get('USD', {})
    price = quote.get('price', 0)
    market_cap = quote.get('market_cap', 0)
    
    # Display position and name
    M5.Display.setCursor(10, 10)
    M5.Display.print(f"#{rank} {name}")
    
    # Display symbol
    M5.Display.setCursor(10, 30)
    M5.Display.print(f"({symbol})")
    
    # Display price
    M5.Display.setCursor(10, 50)
    M5.Display.print(f"Price: {format_price(price)}")
    
    # Display market cap in billions
    M5.Display.setCursor(10, 70)
    M5.Display.print(f"Market Cap: {format_market_cap_billions(market_cap)}")
    
    # Display current index indicator
    M5.Display.setCursor(10, 100)
    M5.Display.print(f"{index + 1}/{len(crypto_data)}")

def setup():
    global crypto_data, current_index
    
    M5.begin()
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Connecting to WiFi...")
    
    # Connect to WiFi
    connect_wifi(WIFI_SSID, WIFI_PASSWORD)
    
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Fetching crypto data...")
    
    # Fetch cryptocurrency data
    response = get_crypto_listings(API_KEY, start=1, limit=10)
    
    if response and response.status_code == 200:
        data = response.json()
        if 'data' in data:
            crypto_data = data['data']
            current_index = 0
            display_crypto(current_index)
            print(f"Loaded {len(crypto_data)} cryptocurrencies")
        else:
            M5.Display.clear()
            M5.Display.setCursor(10, 10)
            M5.Display.print("Error: No data")
            print("Error: No data in response")
        response.close()
    else:
        M5.Display.clear()
        M5.Display.setCursor(10, 10)
        if response:
            M5.Display.print(f"Error: {response.status_code}")
            print(f"API Error: {response.status_code}")
            response.close()
        else:
            M5.Display.print("Connection failed")
            print("Connection failed")

def loop():
    global current_index
    
    M5.update()
    
    if M5.BtnA.wasPressed():
        # Cycle to next cryptocurrency
        if crypto_data:
            current_index = (current_index + 1) % len(crypto_data)
            display_crypto(current_index)
            print(f"Switched to index {current_index}")

def run():
    setup()
    while True:
        loop()

# Auto-run on boot
if __name__ == "__main__":
    try:
        run()
    except (Exception, KeyboardInterrupt) as e:
        try:
            from utility import print_error_msg
            print_error_msg(e)
        except ImportError:
            print("Error:", e)
            print("Please update to latest firmware")
