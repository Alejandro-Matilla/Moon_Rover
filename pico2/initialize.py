from machine import Pin
from config import BUTTON, PULLUP

button_pin = Pin(BUTTON, Pin.IN)

pullup_cond = PULLUP
value = 1


def mission_started():
    if pullup_cond:
        value = 0
    else:
        value = 1
    if button_pin.value() == value:
        return True

    else:
        return False



