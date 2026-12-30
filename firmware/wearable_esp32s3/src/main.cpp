#include <Arduino.h>
#include <Wire.h>
#include "board_config.h"
#include "sensors.h"

class SnoozeButton {
 public:
  explicit SnoozeButton(int pin) : pin_(pin) {}
  bool begin() { if (pin_ < 0) return false; pinMode(pin_, INPUT_PULLUP); return true; }
  bool pressed() { bool raw = digitalRead(pin_) == LOW; uint32_t now = millis();
    if (raw != lastRaw_) { lastRaw_ = raw; edgeAt_ = now; }
    bool event = false; if (now - edgeAt_ > 35 && raw != stable_) { stable_ = raw; event = stable_; }
    return event; }
 private: int pin_; bool lastRaw_ = false, stable_ = false; uint32_t edgeAt_ = 0;
};
class HapticDriver {
 public: explicit HapticDriver(int pin): pin_(pin) {}
  bool begin() { if (pin_ < 0) return false; pinMode(pin_, OUTPUT); digitalWrite(pin_, LOW); return true; }
  void pulse(uint16_t durationMs) { if (pin_ < 0) return; digitalWrite(pin_, HIGH); delay(durationMs); digitalWrite(pin_, LOW); }
 private: int pin_;
};

ImuModule imu; OpticalModule optical; PromptDisplay display;
SnoozeButton snooze(PIN_SNOOZE); HapticDriver haptic(PIN_MOTOR);
void setup() {
  Serial.begin(115200);
  if (!pinsConfigured()) { Serial.println("CONFIG_REQUIRED: verify board pins before I/O"); return; }
  Wire.begin(PIN_I2C_SDA, PIN_I2C_SCL);
  const bool imuOk = imu.begin(Wire), ppgOk = optical.begin(Wire), displayOk = display.begin();
  const bool buttonOk = snooze.begin(), hapticOk = haptic.begin();
  Serial.printf("imu=%d ppg=%d display=%d button=%d haptic=%d\n", imuOk, ppgOk, displayOk, buttonOk, hapticOk);
}
void loop() {
  if (!pinsConfigured()) { delay(1000); return; }
  const ImuReading sample = imu.read();
  Serial.printf("imu,t=%lu,ax=%.3f,ay=%.3f,az=%.3f\n", sample.at_ms, sample.ax, sample.ay, sample.az);
  if (snooze.pressed()) Serial.println("prompt_action=snoozed");
  (void)optical.readIr();
  delay(100);
}
