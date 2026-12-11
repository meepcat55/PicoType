from machine import Pin, I2C
import ssd1306
import time
import sys

# ==========================================
# USER CONFIGURATION
# ==========================================
names = [
    "Email",
    "Bank",
    "WiFi",
    "Shopping",
]

passwords = [
    "MyEmailPass1" ,
    "SuperSecret99#",
    "HomeNet2026$",
    "ShopSafe42@",
]

PRESS_ENTER = False  # Set to True to press Enter automatically after typing
WIDTH = 128
HEIGHT = 32          # Change to 32 if using a 0.91" 128x32 OLED
# ==========================================

# Give the OLED power circuit time to stabilize on a cold USB plug-in
time.sleep_ms(150)

# Hardware pins (100 kHz I2C avoids signal corruption)
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=100000)
btn_left = Pin(6, Pin.IN, Pin.PULL_UP)   # Cycle password / Hold at boot for REPL
btn_right = Pin(4, Pin.IN, Pin.PULL_UP)  # Type selected password

# Initialize OLED
devices = i2c.scan()
if not devices:
    raise RuntimeError("OLED not found on GP0/GP1")
oled = ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=devices[0])


def show_message(line1, line2="", line3=""):
    oled.fill(0)
    if HEIGHT >= 64:
        oled.text(line1[:16], 0, 4, 1)
        oled.hline(0, 15, WIDTH, 1)
        oled.text(line2[:16], 0, 26, 1)
        oled.text(line3[:16], 0, 50, 1)
    else:
        oled.text(line1[:16], 0, 2, 1)
        oled.text(line2[:16], 0, 18, 1)
    oled.show()


# ------------------------------------------
# 1. Boot Check: Hold Left (GP6) for REPL Mode
# ------------------------------------------
if btn_left.value() == 0:
    show_message("REPL / DEBUG", "USB HID Off", "Ready to edit")
    print("Left button held at boot: USB HID disabled. REPL active.")
    sys.exit()

if len(names) != len(passwords) or len(names) == 0:
    show_message("LIST ERROR", "Check names &", "passwords count")
    raise ValueError("names and passwords lists must have the same non-zero length.")

# ------------------------------------------
# 2. Initialize USB HID Keyboard
# ------------------------------------------
import usb.device
from usb.device.keyboard import KeyboardInterface, KeyCode

kb = KeyboardInterface()
usb.device.get().init(kb, builtin_driver=True)

show_message("USB KEYBOARD", "Connecting...", "Plug into PC")
while not kb.is_open():
    time.sleep_ms(100)

UNSHIFTED = {
    "a": KeyCode.A, "b": KeyCode.B, "c": KeyCode.C, "d": KeyCode.D,
    "e": KeyCode.E, "f": KeyCode.F, "g": KeyCode.G, "h": KeyCode.H,
    "i": KeyCode.I, "j": KeyCode.J, "k": KeyCode.K, "l": KeyCode.L,
    "m": KeyCode.M, "n": KeyCode.N, "o": KeyCode.O, "p": KeyCode.P,
    "q": KeyCode.Q, "r": KeyCode.R, "s": KeyCode.S, "t": KeyCode.T,
    "u": KeyCode.U, "v": KeyCode.V, "w": KeyCode.W, "x": KeyCode.X,
    "y": KeyCode.Y, "z": KeyCode.Z,
    "0": KeyCode.N0, "1": KeyCode.N1, "2": KeyCode.N2, "3": KeyCode.N3,
    "4": KeyCode.N4, "5": KeyCode.N5, "6": KeyCode.N6, "7": KeyCode.N7,
    "8": KeyCode.N8, "9": KeyCode.N9,
    " ": KeyCode.SPACE, "-": KeyCode.MINUS, "=": KeyCode.EQUAL,
    "[": 0x2F, "]": 0x30, "\\": 0x31, ";": KeyCode.SEMICOLON,
    "'": 0x34, "`": 0x35, ",": KeyCode.COMMA, ".": KeyCode.DOT,
    "/": KeyCode.SLASH,
}

SHIFTED = {
    "!": KeyCode.N1, "@": KeyCode.N2, "#": KeyCode.N3, "$": KeyCode.N4,
    "%": KeyCode.N5, "^": KeyCode.N6, "&": KeyCode.N7, "*": KeyCode.N8,
    "(": KeyCode.N9, ")": KeyCode.N0, "_": KeyCode.MINUS, "+": KeyCode.EQUAL,
    "{": 0x2F, "}": 0x30, "|": 0x31, ":": KeyCode.SEMICOLON,
    '"': 0x34, "~": 0x35, "<": KeyCode.COMMA, ">": KeyCode.DOT,
    "?": KeyCode.SLASH,
}


def send_key(keys):
    try:
        kb.send_keys(keys)
        time.sleep_ms(30)
    finally:
        kb.send_keys([])
        time.sleep_ms(30)


def type_password(text):
    for ch in text:
        if "A" <= ch <= "Z":
            send_key([KeyCode.LEFT_SHIFT, UNSHIFTED[ch.lower()]])
        elif ch in UNSHIFTED:
            send_key([UNSHIFTED[ch]])
        elif ch in SHIFTED:
            send_key([KeyCode.LEFT_SHIFT, SHIFTED[ch]])
    if PRESS_ENTER:
        send_key([KeyCode.ENTER])


def draw_selection(idx):
    header = f"SELECT ({idx + 1}/{len(names)})"
    label = f"> {names[idx]}"
    footer = "L:Next    R:Type"
    show_message(header, label, footer)


# ------------------------------------------
# 3. Main Loop
# ------------------------------------------
current_idx = 0
last_left = 1
last_right = 1
draw_selection(current_idx)

while True:
    left_val = btn_left.value()
    right_val = btn_right.value()

    if left_val == 0 and last_left == 1:
        current_idx = (current_idx + 1) % len(names)
        draw_selection(current_idx)
        time.sleep_ms(180)

    if right_val == 0 and last_right == 1:
        show_message("TYPING...", names[current_idx], "Please wait")
        type_password(passwords[current_idx])
        show_message("SENT!", names[current_idx], "Done")
        time.sleep_ms(900)
        draw_selection(current_idx)

    last_left = left_val
    last_right = right_val
    time.sleep_ms(20)