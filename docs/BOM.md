# K10 pH Titrator — Bill of Materials

[中文版](BOM_CN.md) · [Project README](../README.md) · [User Manual](MANUAL.md)

Revision: 2026-12-24

This list covers one reference-build titrator. Prepare extra parts and laboratory consumables as needed. Every DFRobot item below includes the manufacturer SKU and an official DFRobot link.

## Product photos

Click a product photo to open its listing. Generic parts and supplies are shown as examples. Brands, pack sizes and reagent concentrations in the images are illustrative. [Photo credits](images/README.md)

### DFRobot Parts

| Photo | Qty. | Product | SKU | Function |
|:---:|---:|---|---|---|
| [<img src="images/k10.png" width="115" alt="UNIHIKER K10">](https://www.dfrobot.com/product-2904.html) | 1 | [UNIHIKER K10](https://www.dfrobot.com/product-2904.html) | `DFR0992-EN` (DFR0992 family) | Controller, display, Wi-Fi |
| [<img src="images/sen0161.png" width="115" alt="pH sensor kit">](https://www.dfrobot.com/product-1025.html) | 1 | [Gravity Lab Grade Analog pH Sensor Kit](https://www.dfrobot.com/product-1025.html) | `SEN0161` | pH measurement |
| [<img src="images/ads1115.png" width="115" alt="ADS1115 ADC">](https://www.dfrobot.com/product-1730.html) | 1 | [Gravity: ADS1115 16-Bit ADC Module](https://www.dfrobot.com/product-1730.html) | `DFR0553` | 16-bit pH signal acquisition |
| [<img src="images/kit0176.png" width="115" alt="1 kg scale kit">](https://www.dfrobot.com/product-2289.html) | 1 | [Gravity: I2C 1 kg Weight Sensor Kit (HX711)](https://www.dfrobot.com/product-2289.html) | `KIT0176` | Reactor mass measurement |
| [<img src="images/dfr1261.png" width="115" alt="Peristaltic pump V2">](https://www.dfrobot.com/product-3170.html) | 2 | [Gravity Digital Peristaltic Pump V2](https://www.dfrobot.com/product-3170.html) | `DFR1261` | Titrant and sample delivery |
| [<img src="images/fit1052.png" width="115" alt="Shared 12 V supply">](https://www.dfrobot.com/product-3182.html) | 1 | [12 V / 1 A adapter (5.5 × 2.1 mm DC)](https://www.dfrobot.com/product-3182.html) | `FIT1052` | Shared motor supply for both pumps |

The K10 store SKU may include a regional suffix. The current international DFRobot product page uses `DFR0992-EN`; the hardware family and mechanical model may be labelled `DFR0992`.

### Other Required Parts

| Photo | Qty. | Item | Selection notes |
|:---:|---:|---|---|
| [<img src="images/magnetic-stirrer.png" width="115" alt="Mini magnetic stirrer">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | 1 | [Mini magnetic stirrer](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | Taobao variant ID `5964112535582`. Check whether a stir bar is included and order one separately if needed. |
| [<img src="images/stir-bar.png" width="110" alt="Stir bar">](images/stir-bar.png) | 1 | Stir bar | Order only if the stirrer does not include one. |
| [<img src="images/dc-splitter.png" width="110" alt="DC Y-splitter">](images/dc-splitter.png) | 1 | DC Y-splitter | 5.5 × 2.1 mm DC, one female to two male plugs. Skip if a distribution harness is already fitted. |
| [<img src="images/usb-c.png" width="110" alt="K10 supply and USB-C cable">](images/usb-c.png) | 1 | K10 supply and USB-C cable | Use a suitable supply for the K10. Do not power the pumps from the K10. |
| [<img src="images/beaker.png" width="110" alt="Reaction vessel">](images/beaker.png) | 1 | Reaction vessel | Choose a vessel that fits the KIT0176 platform. Keep the total load, including liquid and fixtures, within 1 kg. |
| [<img src="images/holder.png" width="110" alt="Vessel holder">](images/holder.png) | 1 | Vessel holder | Match the holder to the vessel and platform. The clamp illustrates the type of fitting only. An external stand must not carry any of the weighed load. |

### Tubing and wiring examples

| Photo | Qty. | Item | Selection notes |
|:---:|---:|---|---|
| [<img src="images/tubing.png" width="110" alt="Tubing">](images/tubing.png) | As needed | Tubing | Each pump includes 1 m of silicone tubing. Check the required length and fluid compatibility. |
| [<img src="images/barb.png" width="110" alt="Hose fittings">](images/barb.png) | As needed | Hose fittings | Each pump head includes two fittings. Match any extras to the tubing diameter. |
| [<img src="images/wires.png" width="110" alt="Jumper / Gravity cables">](images/wires.png) | As needed | Jumper / Gravity cables | Check the cables supplied with each kit before ordering extra lengths or connectors. |
| [<img src="images/terminal.png" width="110" alt="Terminal blocks">](images/terminal.png) | As needed | Terminal blocks | Match the wire size and wiring layout. |

### Laboratory supplies and PPE examples

| Photo | Qty. | Item | Selection notes |
|:---:|---:|---|---|
| [<img src="images/buffer.png" width="110" alt="pH buffers">](images/buffer.png) | As needed | pH buffers | Select two buffers for the calibration procedure. |
| [<img src="images/titrant.png" width="110" alt="Titrant">](images/titrant.png) | As needed | Titrant | Choose the reagent and concentration specified by the analytical method. |
| [<img src="images/bottle.png" width="110" alt="Sample container">](images/bottle.png) | As needed | Sample container | Match the material and volume to the sample. |
| [<img src="images/ppe.png" width="110" alt="Protective equipment">](images/ppe.png) | As needed | Protective equipment | Goggles and gloves are shown as examples. Select protection according to the reagent safety data sheets. |

## Ordering and Power Notes

- `SEN0161` includes the probe, BNC signal board and analog cable. Power the board at 5 V. Check the ADS1115 input range and calibrate with two buffer solutions.
- `KIT0176` includes the load cell, signal board, acrylic structure, hardware and one Gravity I2C cable.
- Each DFR1261 includes a motor with driver, a pump head with BPT tubing and two fittings, a three-pin Gravity cable, 1 m of silicone tubing and a 10 mL graduated cylinder. Power is sold separately.
- Connect one FIT1052 to both motor jacks using a DC Y-splitter or the existing distribution harness. Connect the Gravity cable to signal, K10 3.3 V and GND. Never connect 12 V to the K10 or Gravity pins.
- Each motor is rated at 6 W and the FIT1052 at 12 W. This build runs one pump at a time. Before running both together, measure startup and loaded current to verify supply headroom.
- SKU, regional availability and package contents can change; verify the linked DFRobot page before placing a production order.
