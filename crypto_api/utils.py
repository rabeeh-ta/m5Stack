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

def api_get(url, headers=None):
    """
    Make a GET request to a REST API using requests2
    url: API endpoint URL
    headers: Optional dictionary of headers
    Returns: Response object with status_code, text, json() method
    """
    try:
        if headers:
            response = requests2.get(url, headers=headers)
        else:
            response = requests2.get(url)
        return response
    except Exception as e:
        print(f"GET request error: {e}")
        return None

def get_crypto_listings(api_key, start=1, limit=10):
    """
    Fetch cryptocurrency listings from CoinMarketCap API
    api_key: CoinMarketCap API key
    start: Starting rank (default: 1)
    limit: Number of results (default: 10)
    Returns: Response object with JSON data
    """
    url = f"https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest?start={start}&limit={limit}&convert=usd"
    
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "HTTPie",
        "X-Cmc_pro_api_key": api_key
    }
    
    return api_get(url, headers=headers)

