# Low-Voltage Maker Electronics Quick Sheet

- **Ohm's Law**: `V = I × R` | **Power (Watts)**: `P = V × I` (confirm resistor wattage `>= 2×` calculated `P`!).
- **Logic Levels**: Arduino Uno = `5V`; **ESP32 / Raspberry Pi Pico / STM32 = `3.3V` ONLY** (use a bidirectional logic-level shifter when mixing `5V` sensors with `3.3V` boards!).
- **Common Ground Rule**: Separate power supplies for controller + servo/LED strip MUST connect their `GND` wires together so data signals share a reference!
