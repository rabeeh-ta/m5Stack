import M5

def setup():
    M5.begin()
    M5.Display.clear()
    M5.Display.setCursor(10, 10)
    M5.Display.print("Hello World")

def loop():
    M5.update()

def run():
    setup()
    while True:
        loop()

