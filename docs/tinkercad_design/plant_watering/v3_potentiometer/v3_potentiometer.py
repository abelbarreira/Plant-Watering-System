# Potentiometer (P0) -> 0..100 % -> PWM on P8 -> IRLZ44N gate -> 12 V LED
#
# Below THRESHOLD % the LED stays off.
# From THRESHOLD % up, brightness follows the potentiometer.

THRESHOLD = 20  # LED starts lighting at this percentage
MAX_DUTY = 1023  # 1023 = 100 % duty (lower it, e.g. 800, to cap the max brightness)

# 1 ms PWM period (1 kHz) so the LED does not visibly flicker (default is 20 ms)
pins.analog_set_period(AnalogPin.P8, 1000)

while True:
    raw = pins.analog_read_pin(AnalogPin.P0)  # 0..1023
    percent = Math.floor(raw * 100 / 1023)  # 0..100

    if percent < THRESHOLD:
        duty = 0
    else:
        duty = Math.floor(percent * MAX_DUTY / 100)  # proportional brightness

    pins.analog_write_pin(AnalogPin.P8, duty)
    basic.show_number(Math.idiv(percent, 10))  # optional: 0..10 on the LED matrix
    basic.pause(50)
