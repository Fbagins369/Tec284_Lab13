from gpiozero import LED, Button
from time import sleep
import random

led = LED(4)

for i in range (0, 10):
    led.on()
    sleep(4)
    led.off()
    sleep(4)

right_button = Button(15)
left_button = Button(14)

def pressed(button):
    print(str(button.pin.number) + "pressed first!")
    right_button.when_pressed = pressed
    left_button.when_pressed = pressed

input("hi")

def pressed(button):
    if button.pin.number == 14:
        print(left_name + "pressed first!")
    elif button.pin.number == 15:
        print(right_name + "pressed first!")