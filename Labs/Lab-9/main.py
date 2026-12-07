import network
import time
import BlynkLib
from machine import Pin

# --- 1. CONFIGURATION ---
WIFI_SSID = 'Wokwi-GUEST'
WIFI_PASS = ''
# Paste your Blynk Auth Token here (From Step 1, Item 11)
BLYNK_AUTH = 'YOUR_BLYNK_AUTH_TOKEN_HERE' 

# --- 2. HARDWARE SETUP ---
smart_light = Pin(2, Pin.OUT)
smart_light.value(0)

# --- 3. WI-FI CONNECTION ---
print("Connecting to Wi-Fi...")
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)
while not wifi.isconnected():
    time.sleep(0.5)
print("Wi-Fi Connected!")

# --- 4. BLYNK SETUP ---
print("Connecting to Blynk Cloud...")
blynk = BlynkLib.Blynk(BLYNK_AUTH)

# --- 5. BLYNK CALLBACK FUNCTION ---
# This function runs instantly when you press the button on your mobile app!
# V0 matches the Virtual Pin we set up in the app.
@blynk.on("V0")
def v0_write_handler(value):
    # 'value' comes as a list of strings, e.g., ['1'] or ['0']
    button_state = int(value[0]) 
    
    if button_state == 1:
        smart_light.value(1)
        print("📲 App Command: Light turned ON")
    else:
        smart_light.value(0)
        print("📲 App Command: Light turned OFF")

# --- 6. MAIN LOOP ---
print("System Ready! Open the Blynk app on your phone.")
while True:
    blynk.run()      # Keeps the connection to Blynk alive
    time.sleep(0.1)  # Short delay prevents Wokwi from crashing
