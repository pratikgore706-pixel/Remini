# Research and component reading list

This list records primary manufacturer documentation and peer-reviewed research to consult during design and validation. A citation supports a design question; it does not validate the assembled Remini prototype.

## Manufacturer references

| Topic | Source | Use in this project |
|---|---|---|
| ESP32-S3 | [Espressif ESP32-S3 product overview](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/product-overview.html), [ESP-IDF programming guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/about.html) | SoC capabilities and framework; board pin mapping still comes from exact board documentation |
| ESP32-C3 | [Espressif ESP32-C3 documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/index.html) | Framework and chip reference; SuperMini clone board pinouts can vary |
| MPU6050 | [TDK/InvenSense MPU-6000/MPU-6050 product specification](https://invensense.tdk.com/wp-content/uploads/2015/02/MPU-6000-Datasheet1.pdf) | Register/measurement capabilities; GY-521 breakout compatibility requires separate inspection |
| MAX30102 | [Analog Devices MAX30102 product page and datasheet](https://www.analog.com/en/products/max30102.html) | Bare-device power/interface and optical sensing characteristics; breakout board may add regulators/pull-ups |
| VL53L1X | [ST VL53L1X product page](https://www.st.com/en/imaging-and-photonics-solutions/vl53l1x.html) | Ranging sensor behavior and datasheet; selected breakout details remain to verify |
| WS2812B | [Worldsemi WS2812B product data](https://www.world-semi.com/DownLoadFile/1) | LED protocol/electrical reference; strip revision and actual load must be measured |
| 74AHCT125 | [Nexperia 74AHCT125 datasheet](https://assets.nexperia.com/documents/data-sheet/74AHC_AHCT125.pdf) | Logic buffer limits, pinout and decoupling |
| Li-ion charging | [Microchip MCP73831/2 product page](https://www.microchip.com/en-us/product/MCP73831) | Example of charger design documentation; not a substitute for the actual TP4056 board/cell specifications |
| BLE | [Bluetooth Core Specification](https://www.bluetooth.com/specifications/specs/core-specification-5-4/) | Advertising and GATT terminology; confirm the exact supported core version in selected SDK |

## Research and interaction references

| Source | Relevance |
|---|---|
| Sucerquia et al., [“SisFall: A Fall and Movement Dataset”](https://doi.org/10.3390/s17010198), *Sensors*, 2017 | Illustrates dataset composition and the drop in performance in older participants; a public dataset is not sufficient clinical validation |
| Silva et al., [“Cross-dataset evaluation of wearable fall detection systems…”](https://doi.org/10.1016/j.measurement.2024.114992), *Measurement*, 2024 | Supports cross-dataset and real-world validation concerns |
| Kwon & Clifford, [“Indoor Localization Using Multi-Bluetooth Beacon Deployment…”](https://doi.org/10.1049/dgt2.70001), 2025 | Reports RSSI variability from obstacles, people and interference |
| Marek, Grochla & Duda, [“Channel State Information Variability in BLE Positioning Measurements”](https://doi.org/10.1007/978-3-030-92604-5_26), 2021 | Notes orientation and multipath effects in BLE beacon observations |
| Alzheimer’s Association, [Dementia Care Practice Recommendations](https://www.alz.org/professionals/professional-providers/dementia_care_practice_recommendations) | Person-centered care and communication practice background; adapt with local clinical and caregiver review |
| NIA, [Alzheimer’s caregiving: communicating](https://www.nia.nih.gov/health/alzheimers-caregiving/communicating) | Practical communication guidance for caregivers |

## Engineering follow-up

Record exact datasheet revisions, breakout board links, licenses, and access dates in the bill of materials when the actual purchased modules are identified. Validate all electrical values against those exact revisions.
