#include <Arduino.h>
#include <BLEDevice.h>
#include <BLEAdvertising.h>
#include <string>
// Replace with provisioned, non-identifying room label. No GPIO required.
static const char* ROOM_ID = "bedroom-unconfigured";
void setup() {
  Serial.begin(115200);
  BLEDevice::init("Remini-room");
  BLEAdvertisementData data; data.setName(std::string("RM1:") + ROOM_ID);
  auto* adv = BLEDevice::getAdvertising(); adv->setAdvertisementData(data); adv->start();
  Serial.println("BLE room advertisement started");
}
void loop() { delay(1000); }
