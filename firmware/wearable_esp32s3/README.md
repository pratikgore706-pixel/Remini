# Wearable ESP32-S3 firmware

Initial Arduino/PlatformIO scaffold for ESP32-S3-Zero. PlatformIO's generic `esp32-s3-devkitc-1` target is a toolchain placeholder and is not a declaration that this is the exact board. Set/verify the board target before compiling for hardware.

`board_config.h` intentionally uses `PIN_UNASSIGNED`; no pin is accessed until replaced with a verified assignment. The source drawing labels GPIO1/2 (I²C), GPIO7 (battery divider), GPIO10 (snooze), GPIO12 (MPU interrupt), GPIO13 (motor drive). Confirm exact board pinout and electrical wiring before entering them. Libraries are declared in `platformio.ini`; installation/build requires network access and PlatformIO.
