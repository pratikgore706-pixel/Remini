#pragma once
#include <Arduino.h>
// Drawing candidates are deliberately not enabled as assignments.
constexpr int PIN_UNASSIGNED = -1;
constexpr int PIN_I2C_SDA = PIN_UNASSIGNED;
constexpr int PIN_I2C_SCL = PIN_UNASSIGNED;
constexpr int PIN_BATTERY_ADC = PIN_UNASSIGNED;
constexpr int PIN_SNOOZE = PIN_UNASSIGNED;
constexpr int PIN_MPU_INT = PIN_UNASSIGNED;
constexpr int PIN_MOTOR = PIN_UNASSIGNED;
constexpr bool pinsConfigured() {
  return PIN_I2C_SDA >= 0 && PIN_I2C_SCL >= 0 && PIN_BATTERY_ADC >= 0 &&
         PIN_SNOOZE >= 0 && PIN_MPU_INT >= 0 && PIN_MOTOR >= 0;
}
