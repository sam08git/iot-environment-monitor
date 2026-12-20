# ESP32 Environmental Monitor

Reads a DHT22 temperature/humidity sensor and emits JSON telemetry over serial. Includes an offline Python model for validation.

## Run

```sh
python -m unittest -v
# Open firmware/firmware.ino in Arduino IDE; install DHT sensor library and Adafruit Unified Sensor.
```

## Architecture

Input → validation / processing → output

## Files

- `firmware/firmware.ino`
- `telemetry.py`
- `test_telemetry.py`
- `sample.jsonl`

## Scope and limitations

ESP32 + DHT22, 3.3 V supply, GPIO 4 data, 10 kΩ pull-up to 3.3 V (bare sensor). Hardware and Arduino compilation not verified here. Serial telemetry only; no network or cloud service.

## Status

Independent learning portfolio prototype. See test instructions above. No employer material or claimed hardware validation.

[Engineering validation report](https://github.com/sam08git/sam08git/blob/main/VALIDATION.md)
