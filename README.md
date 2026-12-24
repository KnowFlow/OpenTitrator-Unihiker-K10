# Unihiker K10 pH Titrator

[中文](README_CN.md) · [Bill of Materials](docs/BOM.md) · [物料清单](docs/BOM_CN.md) · [User Manual](docs/MANUAL.md) · [使用说明书](docs/MANUAL_CN.md) · [Roadmap](docs/ROADMAP.md) · [路线图](docs/ROADMAP_CN.md)

A standalone pH titration controller for the **UNIHIKER K10** (ESP32-S3). It automates acid–base titration with an adaptive pure-pulse dosing strategy, dual peristaltic pumps, a SEN0161 pH kit with an ADS1115 ADC, a magnetic stirrer, and an I2C electronic scale.

---

## K10 display screenshots

These four 240 × 320 K10 screen captures come from the [esp32sim test run](docs/SIMULATION.md).

| Power on | Sample filling paused | Emergency stop | Target reached |
| :---: | :---: | :---: | :---: |
| [![K10 Power on · MODE](docs/screenshots/sim-idle.png)](docs/screenshots/sim-idle.png) | [![K10 Sample filling paused · PAUSE](docs/screenshots/sim-pause.png)](docs/screenshots/sim-pause.png) | [![K10 Emergency stop · DONE (Emergency stop)](docs/screenshots/sim-panic.png)](docs/screenshots/sim-panic.png) | [![K10 Target reached · DONE (Target reached)](docs/screenshots/sim-endpoint.png)](docs/screenshots/sim-endpoint.png) |

The simulator uses a built-in font and shows run status on line 9. The board displays its network address there. [Screen guide](docs/MANUAL.md#5-understanding-the-screen)

---

## Hardware

| Component | Interface | Address / Pin | Notes |
|-----------|-----------|---------------|-------|
| [UNIHIKER K10](https://www.dfrobot.com/product-2904.html) | — | — | DFRobot `DFR0992-EN`; Arduino core `UNIHIKER:esp32:k10` |
| [Gravity Lab Grade Analog pH Sensor Kit](https://www.dfrobot.com/product-1025.html) | Analog | ADS1115 A1 | 1 × `SEN0161` with probe and 5 V signal board |
| [Gravity ADS1115 ADC](https://www.dfrobot.com/product-1730.html) | I2C | `0x49` | DFRobot `DFR0553`; conditioned pH output on A1 |
| [DFRobot KIT0176 scale](https://www.dfrobot.com/product-2289.html) | I2C | `0x64` | DFRobot `KIT0176`; HX711-based, reads reactor weight |
| [Mini magnetic stirrer](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | Manual speed control | — | 1 unit with a stir bar for mixing the sample |
| Titrant pump | Servo PPM | `P0` | [Gravity Digital Peristaltic Pump V2 (DFR1261)](https://www.dfrobot.com/product-3170.html) |
| Sample pump | Servo PPM | `P1` | [Gravity Digital Peristaltic Pump V2 (DFR1261)](https://www.dfrobot.com/product-3170.html) |
| Pump power | One shared adapter | DC jack | [12 V / 1 A adapter (5.5 × 2.1 mm DC) (FIT1052)](https://www.dfrobot.com/product-3182.html) |

### Parts and supplies

Click a product photo to open its listing. Photos from the stir bar onward are examples. Brands, pack sizes and reagent concentrations in the images are illustrative. [Photo credits](docs/images/README.md)

| [<img src="docs/images/k10.png" width="142" alt="UNIHIKER K10">](https://www.dfrobot.com/product-2904.html)<br>[UNIHIKER K10 × 1](https://www.dfrobot.com/product-2904.html) | [<img src="docs/images/sen0161.png" width="142" alt="pH sensor kit">](https://www.dfrobot.com/product-1025.html)<br>[pH sensor kit × 1](https://www.dfrobot.com/product-1025.html) | [<img src="docs/images/ads1115.png" width="142" alt="ADS1115 ADC">](https://www.dfrobot.com/product-1730.html)<br>[ADS1115 ADC × 1](https://www.dfrobot.com/product-1730.html) | [<img src="docs/images/kit0176.png" width="142" alt="1 kg scale kit">](https://www.dfrobot.com/product-2289.html)<br>[1 kg scale kit × 1](https://www.dfrobot.com/product-2289.html) |
|:---:|:---:|:---:|:---:|
| [<img src="docs/images/dfr1261.png" width="142" alt="Peristaltic pump V2">](https://www.dfrobot.com/product-3170.html)<br>[Peristaltic pump V2 × 2](https://www.dfrobot.com/product-3170.html) | [<img src="docs/images/fit1052.png" width="142" alt="Shared 12 V supply">](https://www.dfrobot.com/product-3182.html)<br>[Shared 12 V supply × 1](https://www.dfrobot.com/product-3182.html) | [<img src="docs/images/magnetic-stirrer.png" width="142" alt="Mini magnetic stirrer">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582)<br>[Mini magnetic stirrer × 1](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | [<img src="docs/images/stir-bar.png" width="142" alt="Stir bar">](docs/images/stir-bar.png)<br>Stir bar |
| [<img src="docs/images/dc-splitter.png" width="142" alt="DC Y-splitter">](docs/images/dc-splitter.png)<br>DC Y-splitter | [<img src="docs/images/usb-c.png" width="142" alt="K10 supply and USB-C cable">](docs/images/usb-c.png)<br>K10 supply and USB-C cable | [<img src="docs/images/beaker.png" width="142" alt="Reaction vessel">](docs/images/beaker.png)<br>Reaction vessel | [<img src="docs/images/holder.png" width="142" alt="Vessel holder">](docs/images/holder.png)<br>Vessel holder |
| [<img src="docs/images/tubing.png" width="142" alt="Tubing">](docs/images/tubing.png)<br>Tubing | [<img src="docs/images/barb.png" width="142" alt="Hose fittings">](docs/images/barb.png)<br>Hose fittings | [<img src="docs/images/wires.png" width="142" alt="Jumper / Gravity cables">](docs/images/wires.png)<br>Jumper / Gravity cables | [<img src="docs/images/terminal.png" width="142" alt="Terminal blocks">](docs/images/terminal.png)<br>Terminal blocks |
| [<img src="docs/images/buffer.png" width="142" alt="pH buffers">](docs/images/buffer.png)<br>pH buffers | [<img src="docs/images/titrant.png" width="142" alt="Titrant">](docs/images/titrant.png)<br>Titrant | [<img src="docs/images/bottle.png" width="142" alt="Sample container">](docs/images/bottle.png)<br>Sample container | [<img src="docs/images/ppe.png" width="142" alt="Protective equipment">](docs/images/ppe.png)<br>Protective equipment |

See the complete [Bill of Materials](docs/BOM.md) for quantities, official DFRobot SKUs and ordering notes.

### Wiring diagram (conceptual)

```text
K10 (3.3 V I2C)          ADS1115 (0x49)           Scale (0x64)
├─ SDA ──────────────────┬────────────────────────┬
├─ SCL ──────────────────┼────────────────────────┤
├─ GND ──────────────────┴────────────────────────┴
│
├─ P0  ──► Titrant pump servo signal
├─ P1  ──► Sample pump servo signal
└─ 3.3 V / GND ─► Gravity VCC / GND on both pumps

1 × FIT1052 ─► DC Y-splitter ─► both 12 V pump jacks
```

## Simulate the K10 without hardware

Install PlatformIO and [esp32sim with K10 support](https://github.com/rockets-cn/unihiker-k10-skills/blob/master/unihiker-k10-platformio/references/k10-esp32sim-simulation.md). From the project root, run the following command without a board or device credentials.

```sh
python scripts/k10_sim.py
```

This builds only `unihiker-sim` and checks startup, pause during filling, emergency stop and the pH endpoint. Find the TFT frames, button scripts and logs in `build/sim/`. To repeat one case after building, run `python scripts/k10_sim.py --no-build --case endpoint`. See the [simulation guide](docs/SIMULATION.md).

---

## Software Highlights

### Latest update report — 2026-07-14

- The monolithic titration sketch was split into testable run-engine, web-shell, page, escaping, and browser-script modules.
- HTTP write operations use `POST`, authenticated sessions, command/state permissions, rate limiting, and a USB administrator-recovery path.
- Pump timing overflow protection, watchdog/safety-stop paths, endpoint hold behavior, calibration validity checks, and EQP/curve-replay coverage were added.
- Browser-side run records support final-record persistence (IndexedDB), replay analysis, printable reports, and CSV/JSON export; records never write back to the device automatically.
- The web UI now has an English/Chinese selector. Chinese text is loaded through a separate `/i18n-zh.js` resource so the primary controller page stays within the K10's safe HTML-memory budget.
- The English/Chinese UI coverage, including runtime messages and saved-record controls, is complete. The selected language is retained in the browser.
- The current firmware has been compiled and installed through authenticated HTTP OTA. Automated authentication, safety, engine, curve-replay, record-persistence, and bilingual-UI checks cover the current implementation.

Remaining validation is primarily physical: tune EDTA automatic-EQP thresholds against real hardness samples and complete labelled-device acceptance checks before treating a build as production-ready.

### Web Screenshots

| Run | Calibration | Manual |
|-----|-------------|--------|
| ![Run tab in English](docs/screenshots/web-run-en.png) | ![Calibration tab in English](docs/screenshots/web-cal-en.png) | ![Manual tab in English](docs/screenshots/web-manual-en.png) |

| Admin | Guide |
|-------|-------|
| ![Admin tab in English](docs/screenshots/web-admin-en.png) | ![Guide tab in English](docs/screenshots/web-guide-en.png) |

### Adaptive Pure-Pulse Titration
Instead of continuous PWM, the controller doses the titrant in **timed pulses** whose length and settle time adapt to how far the current pH is from the target:

![Titration curve](titration_curve.png)

The S-shaped curve above illustrates why pulse dosing works: near the steep equivalence point, even a small dose causes a large pH jump. The controller detects this via `dpH/dt` and switches to micro-pulses with longer settle times.

| Zone | Error threshold | Pulse | Settle | Purpose |
|------|----------|-------|--------|---------|
| Steep | `|dpH/dt| > 0.08` | 25 ms | 15 s | Near equivalence point, prevent overshoot |
| Far | `> controlBand × 3` | 450 ms | 5 s | Faster approach while far from endpoint |
| Medium | `> controlBand` | 150 ms | 8 s | Controlled approach |
| Near | `> controlBand × 0.33` | 60 ms | 12 s | Fine-tuning |
| Micro | `≤ controlBand × 0.33` | 25 ms | 15 s | Final micro-dose if still below endpoint |
| Endpoint | `≤ tolerance` or predictive stop | — | — | Stop, target reached |

A `TitrationDynamics` tracker watches `dpH/dt` and halts immediately if the curve shows overshoot. Each dose decision also carries its own settling interval, clamped by the configured `Min / Max settle s`, so the controller waits long enough for mixing and electrode response before reading pH again. Default pH `controlBand` is `0.30`, so Far/Medium/Near thresholds are approximately `0.90`, `0.30`, and `0.10` pH.

### Automatic Pump Calibration
From **SetupReady**, press **B** to enter calibration. The controller runs each pump for exactly 2 seconds, waits 5 seconds after each pump stops, measures the weight change on the scale, computes the flow rate (g/s), and saves it to ESP32 Preferences.

Pump speed is configurable per pump as a servo PWM pulse width. The default `1000us` preserves the original speed; values closer to `1500us` run slower. Recalibrate pump g/s after changing PWM speed so dosing estimates match the actual flow.

### Calibration Page
The web **Calibration** tab separates pump flow, scale, pH/mV sensor, and titrant standard settings. The pH/mV section displays two-point slope percentage, pH 7 offset, and calibration status. **Reset pH/mV filter** only restarts acquisition filtering; it does not overwrite the saved two-point calibration. Titrant molarity, blank, and result formula remain in the **Admin** tab.

### Network & Remote Control
- **AP mode** is always on (`K10-pH-Titrator` / `12345678`).
- Optional **STA WiFi** configurable from the web UI and persisted in flash.
- Responsive web dashboard with live `/json` polling (2 s).
- Browser-side titration curves with pH/mV plotting and CSV/JSON export to the computer.
- **HTTP OTA** via `POST /ota` for browser-less firmware updates.
- Arduino OTA (UDP 3232) also available.

### Safety
- Pump stops on boot, error, completion, emergency stop, and OTA start.
- Sensor-fault detection (stuck ADC values 0 or 1023) triggers emergency stop.
- Dual-stage filtering: EMA inside the pH driver + median-trimmed-mean (`PhFilter`) in the control loop.

---

## ToDo / Roadmap

The project is evolving from a pH titrator into a general potentiometric titrator. See the [English roadmap](docs/ROADMAP.md) or [Chinese roadmap](docs/ROADMAP_CN.md). Current priorities:

- [x] Method presets for pH, mV, EDTA hardness, and manual methods.
- [x] Parameterized EP endpoint control: control band, hold time, stability threshold, and max time.
- [x] Web-side curves: browser records `/json` data, saves on the computer, and exports CSV/JSON.
- [x] Lightweight EQP analysis: compute slope from curve data and mark the equivalence point.
- [x] Result calculation for acid/base concentration, EDTA hardness, and manual factors.
- [x] Method-level blank and auxiliary values: store blank, manual molarity, density, and manual factor per Method.
- [x] EDTA hardness method refinement: use mV curve slope to stop at an automatic equivalence point instead of a fixed mV target.
- [x] Browser run records: finalized-run IndexedDB persistence, replay analysis, printable reports, and a 50-record retention limit.
- [x] Authenticated POST control, factory recovery, USB administrator recovery, and bilingual Web UI.
- [ ] Validate and tune automatic EDTA EQP behavior with real hardness samples.
- [ ] Complete labelled-device provisioning and onsite safety/acceptance tests for each production unit.
- [ ] Calcium/magnesium two-step hardness workflow with pH-condition guidance.
- [ ] Advanced features: method workflow editor, sample series, report templates, and multi-run comparison.

---

## Quick Start

### 1. Build

```bash
arduino-cli compile --fqbn UNIHIKER:esp32:k10 ./ph_titrator
```

### 2. Upload (USB)

```bash
arduino-cli upload -p COM4 --fqbn UNIHIKER:esp32:k10 ./ph_titrator
```

### 3. Upload (HTTP OTA)

```bash
python scripts/ota_upload.py ph_titrator/build/ph_titrator.ino.bin --ip DEVICE_IP --token SESSION_TOKEN
```

HTTP OTA stops and locks both pumps before flash writing. A successful update restarts into SetupMode and never resumes the interrupted run. After a failed or aborted upload, use the Web Reset control; hardware A/B buttons are not required for recovery.

### 4. Connect

Join the `K10-pH-Titrator` WiFi, open the AP IP shown on the K10 screen (usually `http://192.168.4.1/`), or use the STA IP if configured.

---

## On-Device Controls

| State | Button A | Button B | AB Short | AB Long |
|-------|----------|----------|----------|---------|
| SetupMode | Toggle mode | Toggle mode | → SetupTarget | Panic |
| SetupTarget | Target –0.05 | Target +0.05 | → SetupReady | Panic |
| SetupReady | Tare | **Calibrate** | Start titration | Panic |
| Running / Dosing / … | — | — | Pause | Panic |
| Paused | — | — | Resume | Panic |
| Calibrating | Cancel | Cancel | Cancel | Panic |
| Done / Error | — | — | Reset | Panic |

---

## Web UI Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard |
| `/json` | GET | Live status JSON |
| `/set` | POST | Save settings (`mode`, `target`, `max`, `sample`, `titrant`, `titrant_m`, `blank_g`, `titrant_density`, `sample_density`, `ssid`, `wifi_password`) |
| `/action` | POST | Authenticated commands in the request body: `start`, `start_existing`, `stop`, `tare`, `reset` |
| `/panic` | POST | Anonymous emergency stop; immediately stops both pumps |
| `/ota` | POST | Firmware binary upload |

---

## RunEngine lifecycle boundary

`RunEngine` owns the active experiment lifecycle and its history: phase; filling/progress; run, pulse, and settle timers; dosing dynamics; endpoint hold; equivalence-point (EQP) tracking; predose progress; active mass/result selection; and emergency stop. It is a pure C++17 boundary with fixed memory budgets: `sizeof(RunEngine) <= 4096` and `sizeof(RunInput) + sizeof(RunOutput) <= 1024`.

`control_logic.h` provides pure calculations and reusable value types; it does not own live experiment state. The sketch owns hardware and sensors, Web/authentication, OTA, display, setup/calibration, persistence, and only translates inputs into `RunInput` and `RunOutput` intentions back to hardware/UI.

Every active-run entry point uses the same command mapping:

| Source | `RunCommand` |
|--------|--------------|
| Web/panel Start | `StartNormal` |
| Start existing sample | `StartExistingSample` |
| Stop/pause | `Pause` |
| Paused Start/resume | `Resume` |
| Reset | `Reset` |
| Main loop | `Tick` |
| AB-long and Web panic | `EmergencyStop` |

Resume always re-enters `FilterWarmup`; the display tells the operator `正在重新稳定信号` while the signal is re-stabilized. `requestedSettleMs` is display/diagnostic metadata only. It cannot advance lifecycle transitions; only engine time and input sensor facts can do that.

Automated verification and authenticated OTA deployment have been completed for the current development device. Production readiness is still per-device: provision the unique factory credential and label, then complete onsite pump-stop, login/recovery, sensor, and representative-run acceptance checks.

---

## Project Structure

```
ph_titrator/
├── ph_titrator.ino      # Hardware, sensors, display, Web routes, and adapters
├── run_engine.*         # Testable active-run lifecycle
├── control_logic.h      # Titration math, filters, and adaptive dose logic
├── auth_*               # Authentication, persistence, crypto, and USB recovery
├── web_ui_*             # Web shell, page, script, escaping, and translations
└── partitions.csv       # 16 MB OTA partition table

tests/                   # Native, Python, PowerShell, and browser-JS checks

scripts/
├── ota_upload.*         # Authenticated HTTP OTA helpers
├── generate_factory_auth.py
└── generate_recovery_admin.py
```

---

## Web authentication and provisioning

On first setup, sign in with the unique factory password printed on the device label and choose the administrator password. Keep the label private for Web-only password recovery; recovery stops both pumps, clears active sessions, and returns the instrument to `SetupMode`. Log out on shared computers. Sessions expire after 30 minutes without a successful authenticated write.

All control and settings integrations now use authenticated `POST` requests; legacy `GET` integrations are incompatible. OTA also requires a current session token: `python scripts/ota_upload.py firmware.bin --ip DEVICE_IP --token SESSION_TOKEN` or `.\scripts\ota_upload.ps1 -Bin firmware.bin -Ip DEVICE_IP -Token SESSION_TOKEN`. The helpers send the token in `X-Session-Token` and do not print it.

Manufacturing must run `generate_factory_auth.py` once per device, compile its generated header into that device only, attach the matching label, and delete both generated artifacts after the build. Never reuse or commit credentials or labels.

HTTP authentication remains plaintext on the local network and does not protect against a packet sniffer. Use the device AP or a trusted LAN.

## License

MIT — see repository for details.
