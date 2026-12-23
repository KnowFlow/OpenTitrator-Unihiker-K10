# K10 滴定仪仿真 / K10 titrator simulation

[中文项目说明](../README_CN.md) · [English README](../README.md)

## 环境与运行 / Setup and run

在项目根目录运行。需 Python 3.9+、PlatformIO、支持 `unihiker-k10` 的 esp32sim 和 ESP32-S3 ROM。若已有仿真器，直接运行最后一条命令。首次安装可在 Bash 或 Windows Git Bash 中使用下列步骤。安装编译依赖及 ROM 获取方式见 [K10 仿真指南](https://github.com/rockets-cn/unihiker-k10-skills/blob/master/unihiker-k10-platformio/references/k10-esp32sim-simulation.md)。

Run from the repository root with Python 3.9+, PlatformIO, K10-enabled esp32sim and the ESP32-S3 mask ROM. If already installed, use just the last command. The optional setup steps below use Bash or Git Bash. See the linked guide for Rust, build tools and ROM prerequisites.

```sh
git clone https://github.com/rockets-cn/unihiker-k10-skills.git ../unihiker-k10-skills
bash ../unihiker-k10-skills/unihiker-k10-platformio/scripts/k10-sim-setup.sh
python scripts/k10_sim.py
```

| 可选环境变量 / Override | 默认路径 / Default |
|---|---|
| `ESP32SIM` | `~/.k10-esp32sim/target/release/esp32sim` (Windows `.exe`) |
| `ESP32SIM_ROM` | `~/.platformio/packages/tool-esp-rom-elfs/esp32s3_rev0_rom.elf` |

脚本加载 `.pio/build/unihiker-sim/` 中的 bootloader、分区表和应用，模拟 16 MB Flash 与 8 MB PSRAM。仿真专用构建不连接网络、不加载设备凭据、不向 P0/P1 输出控制信号。实机仍用 `unihiker`。请勿将仿真镜像烧录到设备。

The runner boots the three images in `.pio/build/unihiker-sim/` with 16 MB flash and 8 MB PSRAM. The simulator build skips networking and device credentials and drives virtual pumps only. Keep `unihiker` for hardware. Do not flash the simulator image.

## 测试场景 / Cases

| `--case` | 操作 / Input | 验证 / Checks |
|---|---|---|
| `idle` | 无按键 / No input | MODE，双泵关闭 / Both pumps off |
| `pause` | 加样时短按 A+B / Tap A+B while filling | PAUSE，停泵，无结果 / Pumps off, no result |
| `panic` | 加样时长按 A+B / Hold A+B while filling | Emergency stop，双泵关闭，无结果 / Pumps off, no result |
| `endpoint` | 连续三次短按 A+B / Tap A+B three times | 加样、滤波、加药、静置、终点保持至少 5 秒并出结果 / Fill, filter, dose, settle, hold for at least 5 s, finalize |

```sh
pio run -e unihiker-sim
python scripts/k10_sim.py --no-build --case endpoint
```

每次运行输出 `build/sim/<case>.png`、`.txt` 和 `.log`。日志中 `pumps=10` 表示样品泵开启，`01` 表示滴定泵开启，`00` 表示两泵均关闭。旧版 K10 板卡模型会联动 A、B 两键，脚本在同一时刻驱动两键，未验证单键独立操作。仿真器缺少 GT30 字库芯片，仿真界面沿用固件各行数据，改用 LVGL 内置字体，将网络地址行改为运行状态。

Each case writes a PNG, input script and log under `build/sim/`. The two bits in `pumps` report sample then titrant output. Both keys are pressed together for compatibility with older coupled-button models. These cases do not test independent keys. The simulator uses the same rows with LVGL's built-in font in place of the external GT30 chip and displays run status in place of an IP address.

## 仿真记录 / Example run

2026-12-23 · esp32sim 0.4.0 · UNIHIKER K10 · 240 × 320

| 开机 / Idle | 暂停 / Pause | 急停 / Emergency stop | 终点 / Endpoint |
|---|---|---|---|
| ![MODE](screenshots/sim-idle.png) | ![PAUSE](screenshots/sim-pause.png) | ![Emergency stop](screenshots/sim-panic.png) | ![Target reached](screenshots/sim-endpoint.png) |

本次终点测试在 36.347 s 开始保持，42.407 s 完成，pH 7.000，两路泵关闭。样品 20.224 g、滴定剂 0.310 g 均为模型输出。不同版本的模拟器可能产生不同的时序和累计质量。

In this run the hold began at 36.347 s and completed at 42.407 s with pH 7.000 and both pumps off. Sample mass (20.224 g) and titrant mass (0.310 g) are simulated. Timing and integrated mass can vary by emulator version.

## 模型边界 / Model limits

两台虚拟泵根据控制器输出的脉宽与实际启停时间累计质量。1000 μs 对应示例流量 2 g/s，1500 μs 对应停止。电子秤回传累计质量减去皮重。模拟 pH 从 5.8 随滴定剂质量线性上升，到 0.06 g 时封顶为 7.0，再按校准参数反算 ADS1115 原始计数，进入固件滤波和控制流程。这组数值用于测试状态机，不能用于预测真实滴定曲线、校准泵或判断计量精度。真实传感器、供电、Wi-Fi 和 OTA 需实机验证。

Virtual mass integrates commanded pulse width and on-time, including burst gaps. The example rate is 2 g/s at 1000 μs and zero at 1500 μs. Scale readings sum both masses minus tare. Synthetic pH rises linearly from 5.8 to a plateau of 7.0 at 0.06 g of titrant, then maps back to ADS counts for the firmware filters and controller. This fixture tests state transitions. It cannot predict chemical behavior or dosing accuracy. Check physical sensors, pump calibration, power, Wi-Fi and OTA on hardware.
