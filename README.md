# PicoType
A small gadget that you can load your passwords onto and have them be automatically typed
<img width="978" height="1303" alt="image" src="https://github.com/user-attachments/assets/befa7e34-5827-45b0-a408-0f1d0141665c" />
<br>
AI USAGE DISCLOSURE: Google Gemini was used for the development of main.py and did most of the work aside from a few tweaks
## Parts used
- 30mm*70mm protoboard
- rp2040 zero
- 2 tactile buttons
- 0.91 Inch I2C ssd1306 OLED Display 128x32
- magnet wire
- copper wire
- solder
- flux
- soldering iron
- utility knife

## Setup

<img width="978" height="1303" alt="image" src="https://github.com/user-attachments/assets/17d46464-d468-4c4d-bc42-67819eaf6c17" />
<img width="978" height="1303" alt="image" src="https://github.com/user-attachments/assets/472e2254-de8f-4035-ab17-8368bcb8d386" />

<br>

Use magnet wire to connect the GND and 3V3 lines on the OLED as they will be crossing. Measure the length of wire needed then scratch off the insulating coating on the edges using the utility knife. Extend your ground line to the buttons using more magnet wire.

<br>

To install the program just copy over the lib folder and main.py to your picos micropython fs


<br>

## Pin layout 
- SDA>GP0
- SCL>GP1
- Left button>GP6 to GND
- Right button>GP4 to GND

## Usage

Enter the name of the password you want to add in the names list then add the password itself to the passwords list. MAKE SURE THEY ARE IN THE SAME POSITION IN THE LIST OR IT WILL NOT WORK

<br>

pressing the left button cycles to the next password. pressing the right button enters the password

<br>

To add more passwords or modify the code hold the left button when plugging it in to put it in REPL mode

<br>

A quick and dirty snap fit case I made for it https://www.tinkercad.com/things/bVfZc2l8vYz-picotype-enclosure