# VRChapitc

Headpat (and more) haptic feedback for VRChat using OSC.

## Project Overview

This project implements headpat haptic feedback for VRChat avatars using OSC. You can adapt it for any type of haptic interaction. The system detects contact from VRChat contacts added to your avatar—so you'll likely want to customize your own avatar for this purpose.

The code was initially written for personal use, so it may be a bit rough around the edges. There are some unnecessary files included, as I uploaded everything to share with friends interested in similar projects. I plan to improve and clean up the code when I find the motivation.

## Useful Files

There are three main files (plus a couple of extras) you should know about:

**Essential files:**
- `esp32c3/main.py`
- `esp32c3/boot.py`
- `pc/main.py`

`main.py` and `boot.py` are MicroPython scripts for the ESP32 board (I used the Xiao ESP32-C3, but any ESP32 should work with minor modifications). `boot.py` contains Wi-Fi credentials—be sure to update it. `pc/main.py` is the PC-side script that communicates with VRC OSC and the ESP32.

**Other helpful files:**
- `pc/sender.py`
- `pc/parameterChecker.py`

`parameterChecker.py` helps you find the names of public avatar contact parameters. `sender.py` allows manual control of the haptic feedback (mainly for debugging).

## Troubleshooting

If something isn't working, it might be due to the experimental nature of this project. I may update and fix things in the future (especially once I repair my own haptic device). Please avoid opening issues for now.

---

Feel free to reach out if you want to collaborate or have questions!