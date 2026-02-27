#!/usr/bin/env python3

import smbus
from time import time, sleep
from LCD1602 import CharLCD1602
from gpiozero import Button
from routine import Routine

BUTTON_PIN = 18

routine_example = Routine(["wake up", "drink water", "get dressed"])

lcd1602 = CharLCD1602()
button = Button(BUTTON_PIN)
 
def get_time_elapsed():
    return str(round(time() - routine_example.start_time, 2))

def on_button_press():
	print("Button pressed")
	routine_example.next_step()

def loop():
	lcd1602.init_lcd()
	while True:
		if button.is_pressed:
			on_button_press()
		else:
			lcd1602.clear()
			lcd1602.write(0, 0, routine_example.current_step)
			lcd1602.write(0, 1, get_time_elapsed())
		sleep(0.1)

def destroy():
    lcd1602.clear()

if __name__ == '__main__':
    print ('Program is starting ... ')
    try:
        loop()
    except KeyboardInterrupt:
        destroy()
