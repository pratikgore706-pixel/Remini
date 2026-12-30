#include <Arduino.h>
#include <Wire.h>
#include <BLEDevice.h>
#include <BLEAdvertising.h>
#include <string>
#include <VL53L1X.h>
#include <Adafruit_NeoPixel.h>
#include "board_config.h"

class DoorwayRange {
 public:
  bool begin(TwoWire& wire) { sensor_.setBus(&wire); if (!sensor_.init()) return false; sensor_.setTimeout(100); sensor_.startContinuous(100); return true; }
  bool sample(uint16_t& mm) { if (!sensor_.dataReady()) return false; mm = sensor_.read(); const bool ok = !sensor_.timeoutOccurred() && sensor_.ranging_data.range_status == 0; sensor_.clearInterrupt(); return ok; }
 private: VL53L1X sensor_;
};
class StripOutput {
 public:
  bool begin(int pin) { if (pin < 0) return false; strip_.updateType(NEO_GRB + NEO_KHZ800); strip_.updateLength(30); strip_.setPin(pin); strip_.begin(); strip_.setBrightness(24); off(); return true; }
  void off() { strip_.clear(); strip_.show(); }
  bool setApproachCue(uint8_t brightness) { strip_.setBrightness(brightness > 48 ? 48 : brightness); strip_.fill(strip_.Color(32, 48, 24)); strip_.show(); return true; }
 private: Adafruit_NeoPixel strip_;
};
DoorwayRange rangeSensor; StripOutput strip;
bool doorwayActive = false; uint8_t stableSamples = 0;
// Provisional commissioning parameters, not validated for any installation.
constexpr uint16_t ENTER_MM = 500, LEAVE_MM = 700;
void startBeacon() {
  BLEDevice::init("Remini-room"); BLEAdvertisementData d;
  d.setName(std::string("RM1:washroom-unconfigured"));
  auto* adv = BLEDevice::getAdvertising(); adv->setAdvertisementData(d); adv->start();
}
void setup() {
  Serial.begin(115200); startBeacon();
  if (!pinsConfigured()) { Serial.println("CONFIG_REQUIRED: washroom pins unset; actuators disabled"); return; }
  Wire.begin(PIN_TOF_SDA, PIN_TOF_SCL);
  const bool tofOk = rangeSensor.begin(Wire), stripOk = strip.begin(PIN_LED_DATA);
  Serial.printf("tof=%d strip=%d\n", tofOk, stripOk);
}
void loop() {
  if (!pinsConfigured()) { delay(1000); return; }
  uint16_t mm = 0;
  if (rangeSensor.sample(mm)) {
    const bool candidate = doorwayActive ? mm >= LEAVE_MM : mm <= ENTER_MM;
    stableSamples = candidate ? (stableSamples < 3 ? stableSamples + 1 : 3) : 0;
    if (stableSamples >= 3) { doorwayActive = !doorwayActive; stableSamples = 0;
      if (doorwayActive) strip.setApproachCue(32); else strip.off(); }
    Serial.printf("distance_mm=%u,doorway_active=%d\n", mm, doorwayActive);
  }
  delay(100);
}
