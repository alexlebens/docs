---
title: AirGradient
description: Air quality monitor
icon: material/hvac
---

<h1 align="center">AirGradient ONE</h1>

<figure markdown="span">
  ![AirGradient ONE](../../images/devices/airgradient-one.png){ width="300" loading=lazy .no-image-shadow }
  <figcaption>An indoor air quality monitor that measures CO₂, particulate matter, temperature, humidity, and volatile organic compounds.</figcaption>
</figure>

<div align="center">
  <a href="https://grafana.alexlebens.net/goto/cfoye6enmn2tcf?orgId=1" class="md-button md-button--grafana">Grafana Dashboard</a>
</div>

</br>

## Notes

Used for tracking indoor air quality (CO₂, PM₂.₅, TVOC, NOx, temperature, and humidity) in the homelab environment.

## Vendor Information

[Product Page](https://www.airgradient.com/indoor/){ .md-button .md-button--primary }

### Technical Data

Below is the technical data of the newest version of the AirGradient ONE. Available in our online store.

| Specification                   | Description                                                                                                                                                                                                                                                                                                                                |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Model                           | I-9PSL (AirGradient ONE, 9th Generation)                                                                                                                                                                                                                                                                                                   |
| Microcontroller                 | ESP32-C3-MINI (32-bit RISC-V single-core processor, up to 160MHz, 384 KB ROM, 400 KB SRAM, 8 KB SRAM in RTC, 4 MB flash in chip package)                                                                                                                                                                                                   |
| WiFi                            | 2.4GHz IEEE 802.11 b/g/n-compliant                                                                                                                                                                                                                                                                                                         |
| Display                         | OLED display 1.3 inch (I2C 128x64px)                                                                                                                                                                                                                                                                                                       |
| Bluetooth                       | Bluetooth LE: Bluetooth 5, Bluetooth mesh                                                                                                                                                                                                                                                                                                  |
| Extensions                      | Broken out on PCB: I2C, 3 GPIO, 2 UART                                                                                                                                                                                                                                                                                                     |
| Peripherals                     | 11 RGB-LEDs, Push Button, Reset Button, USB C Connector                                                                                                                                                                                                                                                                                    |
| External Hardware Watchdog      | Texas Instruments TPL5010                                                                                                                                                                                                                                                                                                                  |
| CO₂ Sensor Module               | SenseAir S8 (NDIR). 0 to 10000ppm. Accuracy: ±40 ppm ±3% of reading at 5 to 30°C, 0-85% RH (400 - 2000ppm range) or<br>SenseAir S88 (NDIR). 0 to 10000ppm. Accuracy: ±40 ppm ±3% of reading at 5 to 30°C, 0-85% RH (400 - 3000ppm range)                                                                                                   |
| Particle Sensor Module          | Plantower PMS5003 (laser scattering principle).<br>Accuracy Fully Assembled & Tested Model (I-9PSL-DE_asd): Accuracy PM₂․₅: ±4μg/m³@0-100μg/m³, ±8%@100-500μg/m³.<br>Accuracy Kit Version (I-9PSL-DE_kit): Accuracy PM₂․₅: ±10μg/m³@0-100μg/m³, ±10%@100-500μg/m³.<br>(PM₁ and PM₁₀ are also measured but PM₂․₅ has the highest accuracy). |
| Temperature and Humidity Module | Sensirion SHT40. Accuracy: Temperature ±0.2°C @ -40 to + 125°C; Humidity ±2% RH @ 0 - 100% RH                                                                                                                                                                                                                                              |
| TVOC/NOX Module                 | Sensirion SGP41. Accuracy: TVOC <±15 @ 0 to 500 VOC Index (also available in ppb); NOX <±50 @ 0 - 500 NOX Index                                                                                                                                                                                                                            |
| Enclosure                       | ASA Plastic, UV Resistant and Weather Proof                                                                                                                                                                                                                                                                                                |
| Cable                           | 2m (USB C to USB A) Cable including Data Lines for Flashing                                                                                                                                                                                                                                                                                |
| Power Plug (not included)       | >2A 5V USB A Power Plug is Required                                                                                                                                                                                                                                                                                                        |
| Dimensions & Weight             | 130 x 130 x 35mm, 350 grams                                                                                                                                                                                                                                                                                                                |
| Certifications                  | CE, RoHS, REACH, RESET Air, FCC ID: 2AC7Z-ESPC3MINI                                                                                                                                                                                                                                                                                        |
