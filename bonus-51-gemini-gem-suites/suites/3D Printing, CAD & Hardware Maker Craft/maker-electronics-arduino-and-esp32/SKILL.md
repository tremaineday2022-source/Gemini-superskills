---
name: maker-electronics-arduino-and-esp32
description: Safe beginner-to-intermediate low-voltage maker electronics (3.3V/5V Arduino, ESP32, Raspberry Pi Pico, LEDs, servos, sensors), Ohm's Law sizing, flyback diodes, logic-level safety, and strict mains/LiPo battery safety boundaries. Use when building interactive LED props, smart gadgets, or microcontroller prototypes.
---

# Low-Voltage Maker Electronics (Arduino, ESP32 & LED Props)

Add glowing anime runes, motorized prop hinges, or smart sensors to your 3D prints safely—without frying microcontrollers or risking battery fires!

## 1. The 5 Rules That Prevent Fried Boards

1. **Always Use a Current-Limiting Resistor on LEDs**: `R = (V_supply - V_led) / I_led` (e.g., red LED `2.0V @ 15mA` on `5V` → `200–220 Ω`). Never wire bare LEDs straight across power rails!
2. **Never Power Motors or Bright LED Strips Through Microcontroller GPIO Pins**: GPIO pins safely source only `~12–20 mA` (`ESP32` is strictly **`3.3V` logic**—feeding `5V` into an ESP32 GPIO fries it!). Drive motors/servos/relays through a **MOSFET/driver board** + external power supply + **shared GND wire**!
3. **Flyback Diode on Inductive Loads**: Always place a reverse-biased flyback diode (`1N4007` / `1N5819`) across DC motor or relay coils to absorb lethal voltage kickback spikes.
4. **Addressable LEDs (`WS2812B / NeoPixel`) Budget**: Each RGB pixel draws up to `~60 mA` at full white (`50 LEDs = 3.0 Amps` at `5V`!). Add a `330–470 Ω` data-line resistor and `1000 µF` decoupling cap across `5V/GND`.
5. **Hard Safety Boundaries**: Stay strictly on low-voltage DC (`<= 24V`); **never** wire bare `120V/240V AC` mains without certified enclosed relays/training; treat **puffed/punctured LiPo batteries** as extreme fire hazards (never charge unattended or crush inside tight 3D-printed shells!).

Consult `references/electronics-pin-and-safety-sheet.md` for quick resistor/wiring reminders.
