#pragma once
#include <Arduino.h>
constexpr int PIN_UNASSIGNED = -1;
constexpr int PIN_TOF_SDA = PIN_UNASSIGNED;
constexpr int PIN_TOF_SCL = PIN_UNASSIGNED;
constexpr int PIN_TOF_XSHUT = PIN_UNASSIGNED;
constexpr int PIN_LED_DATA = PIN_UNASSIGNED;
constexpr bool pinsConfigured() { return PIN_TOF_SDA >= 0 && PIN_TOF_SCL >= 0 && PIN_TOF_XSHUT >= 0 && PIN_LED_DATA >= 0; }
