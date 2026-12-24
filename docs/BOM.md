# K10 pH Titrator — Bill of Materials

[中文版](BOM_CN.md) · [Project README](../README.md) · [User Manual](MANUAL.md)

Revision: 2026-12-24

This list covers one reference-build titrator. Quantities do not include optional spares or laboratory consumables. Every DFRobot item below includes the manufacturer SKU and an official DFRobot link.

## DFRobot Parts

| Qty. | Function | DFRobot product | SKU | Official link |
|---:|---|---|---|---|
| 1 | Controller, display, Wi-Fi | UNIHIKER K10 | `DFR0992-EN` (DFR0992 family) | [DFRobot product page](https://www.dfrobot.com/product-2904.html) |
| 1 | pH measurement | Gravity Lab Grade Analog pH Sensor Kit | `SEN0161` | [Product page](https://www.dfrobot.com/product-1025.html) |
| 1 | 16-bit pH signal acquisition | Gravity: ADS1115 16-Bit ADC Module | `DFR0553` | [DFRobot product page](https://www.dfrobot.com/product-1730.html) |
| 1 | Reactor mass measurement | Gravity: I2C 1 kg Weight Sensor Kit (HX711) | `KIT0176` | [DFRobot product page](https://www.dfrobot.com/product-2289.html) |
| 2 | Titrant and sample delivery | Gravity Digital Peristaltic Pump V2 | `DFR1261` | [Product page](https://www.dfrobot.com/product-3170.html) |
| 1 | Shared motor supply for both pumps | 12 V / 1 A adapter (5.5 × 2.1 mm DC) | `FIT1052` | [Product page](https://www.dfrobot.com/product-3182.html) |

The K10 store SKU may include a regional suffix. The current international DFRobot product page uses `DFR0992-EN`; the hardware family and mechanical model may be labelled `DFR0992`.

## Other Required Parts

| Qty. | Item | Selection notes |
|---:|---|---|
| 1 | [Mini magnetic stirrer](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | Taobao variant ID `5964112535582`. Check whether a stir bar is included and order one separately if needed. |
| 1 | 5.5 × 2.1 mm DC Y-splitter | Connect both pump power jacks. Omit if the build already has a distribution harness. |
| 1 | USB-C power supply and cable for K10 | Use a stable supply suitable for the K10. Do not power the pumps from the K10. |
| 1 | Reaction vessel and holder | Must fit the KIT0176 platform and stay within its 1 kg measuring range. |
| As needed | Tubing, fittings, jumper/Gravity cables, terminal blocks | Order extra tubing to suit the assembled plumbing. |
| As needed | Buffer solutions, titrant, sample vessels and PPE | Select for the intended analytical method. |

## Product photos

| [DFRobot SEN0161 pH kit](https://www.dfrobot.com/product-1025.html) | [Mini magnetic stirrer (Taobao listing)](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) |
|:---:|:---:|
| [<img src="images/sen0161.png" width="260" alt="SEN0161 probe, signal board and cable">](https://www.dfrobot.com/product-1025.html) | [<img src="images/magnetic-stirrer.png" width="260" alt="Mini magnetic stirrer with speed knob">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) |

## Ordering and Power Notes

- `SEN0161` includes the probe, BNC signal board and analog cable. Power the board at 5 V. Check the ADS1115 input range and calibrate with two buffer solutions.
- `KIT0176` includes the load cell, signal board, acrylic structure, hardware and one Gravity I2C cable.
- Each DFR1261 includes a motor with driver, a pump head with BPT tubing and two fittings, a three-pin Gravity cable, 1 m of silicone tubing and a 10 mL graduated cylinder. Power is sold separately.
- Connect one FIT1052 to both motor jacks using a DC Y-splitter or the existing distribution harness. Connect the Gravity cable to signal, K10 3.3 V and GND. Never connect 12 V to the K10 or Gravity pins.
- Each motor is rated at 6 W and the FIT1052 at 12 W. This build runs one pump at a time. Before running both together, measure startup and loaded current to verify supply headroom.
- SKU, regional availability and package contents can change; verify the linked DFRobot page before placing a production order.
