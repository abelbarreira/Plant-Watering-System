# V3 Potentiometer

## References

https://www.tinkercad.com/things/4iyPrtnBlYU-copy-of-plantwatering-2/editel?returnTo=https%3A%2F%2Fwww.tinkercad.com%2Fdashboard%2Fdesigns%2Fall

## Description

Using following schematics and bom attached, I want to wire a real similar circuit which:

Microcontroller reads the Potentiometer signal (I have connected it to P0 but if you think is better other one, let me know). Consider the signal as a percentage, from 0% to 100%, the idea is that the LED (12v) start lighting from 20% up, without destroying the LED and I want to control the intensity of the light with the potentiometer

First I want to try in the TinkerCad simulator then I will try the real circuit

1. Does the current wiring/circuit is correct? If not, any changes?
2. Can you give me really simple implementation in Python for the code for the microcontroller following the API: https://editor.tinkercad.com/assets_cc_3ii89fd/js/components/docs/microbit-python/index.html

## Real Circuit

Changes for the real circuit:

Use a 10 kΩ pot instead of 250 Ω.
Connect the 12V supply GND to the micro:bit GND.
Check the IRLZ44N pinout (flat face towards you: Gate, Drain, Source).
The Tinkercad Python won't run on a real micro:bit. Use MakeCode or MicroPython and keep the same logic: read P0, scale to 0–100%, write PWM to P8 only at 20% or above.

How to tell what your LED is:

    Bare LED: a small 3 mm or 5 mm bulb with two metal legs, one longer. It has no markings, a typical rating of about 2 V and 20 mA, and it needs a series resistor. Keep R3.
    12V LED module or strip: it has a small PCB, wires or a connector, and tiny resistors on the board. It's labelled "12V", often with a current or watt rating. It already has its resistor built in, so remove R3 and use it as the load in the same place.

If you're unsure, keep R3. A bare LED is protected by it, and a 12V module will just be dimmer. Never connect a bare LED directly to 12V.
