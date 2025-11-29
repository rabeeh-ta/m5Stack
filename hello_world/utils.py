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

def api_post(url, data=None, json_data=None, headers=None):
    """
    Make a POST request to a REST API using requests2
    url: API endpoint URL
    data: Form data (dict) - will be form encoded
    json_data: JSON data (dict) - will be sent as JSON
    headers: Optional dictionary of headers
    Returns: Response object with status_code, text, json() method
    """
    try:
        if json_data:
            response = requests2.post(url, json=json_data, headers=headers)
        elif data:
            response = requests2.post(url, data=data, headers=headers)
        else:
            response = requests2.post(url, headers=headers)
        return response
    except Exception as e:
        print(f"POST request error: {e}")
        return None

