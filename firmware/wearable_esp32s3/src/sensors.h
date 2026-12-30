#pragma once
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <MAX30105.h>
#include <Adafruit_SSD1306.h>

struct ImuReading { float ax, ay, az, gx, gy, gz; uint32_t at_ms; bool valid; };
class ImuModule {
 public:
  bool begin(TwoWire& wire) { return imu_.begin(0x68, &wire); }
  ImuReading read() {
    sensors_event_t a, g, t; imu_.getEvent(&a, &g, &t);
    return {a.acceleration.x / 9.80665f, a.acceleration.y / 9.80665f,
            a.acceleration.z / 9.80665f, g.gyro.x * 57.29578f,
            g.gyro.y * 57.29578f, g.gyro.z * 57.29578f, millis(), true};
  }
 private: Adafruit_MPU6050 imu_;
};

class OpticalModule {
 public:
  bool begin(TwoWire& wire) { return ppg_.begin(wire, I2C_SPEED_STANDARD); }
  // Exposes raw IR sample only. No heart-rate/SpO2 estimate or diagnosis is made.
  uint32_t readIr() { ppg_.check(); return ppg_.available() ? ppg_.getIR() : 0; }
 private: MAX30105 ppg_;
};

class PromptDisplay {
 public:
  explicit PromptDisplay(TwoWire& wire = Wire) : display_(128, 64, &wire, -1) {}
  bool begin() { return display_.begin(SSD1306_SWITCHCAPVCC, 0x3C); }
  void show(const char* text) { display_.clearDisplay(); display_.setTextSize(1); display_.setTextColor(SSD1306_WHITE); display_.setCursor(0, 0); display_.println(text); display_.display(); }
 private: Adafruit_SSD1306 display_;
};
