# K10 pH 滴定仪 — 使用说明书

---

## 目录

1. [安全警告](#1-安全警告)
2. [包装清单](#2-包装清单)
3. [组装与接线](#3-组装与接线)
4. [首次启动](#4-首次启动)
5. [屏幕显示说明](#5-屏幕显示说明)
6. [工作流程概览](#6-工作流程概览)
7. [分步操作指南](#7-分步操作指南)
   - 7.1 [设置模式](#71-设置模式)
   - 7.2 [蠕动泵校准](#72-蠕动泵校准)
   - 7.3 [电子秤去皮](#73-电子秤去皮)
   - 7.4 [开始滴定](#74-开始滴定)
   - 7.5 [滴定过程中](#75-滴定过程中)
   - 7.6 [滴定结束](#76-滴定结束)
8. [网页仪表盘](#8-网页仪表盘)
9. [OTA 固件更新](#9-ota-固件更新)
10. [故障排除](#10-故障排除)
11. [技术细节](#11-技术细节)
12. [认证与生产配置](#12-认证与生产配置)

---

## 1. 安全警告

- **化学品安全**：操作酸、碱或未知样品时，务必佩戴护目镜和防护手套。
- **电气安全**：K10 由 USB-C 供电。两台 DFR1261 共用一个 12 V 电源。
- **信号共地**：将两台泵的 Gravity GND 与 K10 GND 相连。
- **紧急停止**：任何时候长按 **A+B** 约 1.2 秒即可触发紧急停止，两路泵立即停止。

---

## 2. 包装清单

完整采购清单见[物料清单](BOM_CN.md)，其中包含数量、DFRobot 官方链接和 SKU。

| 数量 | 物料 | DFRobot SKU |
|---:|---|---|
| 1 | [UNIHIKER K10](https://www.dfrobot.com/product-2904.html) | `DFR0992-EN` |
| 1 | [Gravity 实验室级模拟 pH 计套件](https://www.dfrobot.com/product-1025.html) | `SEN0161` |
| 1 | [Gravity ADS1115 16-Bit ADC Module](https://www.dfrobot.com/product-1730.html) | `DFR0553` |
| 1 | [Gravity I2C 1 kg Weight Sensor Kit](https://www.dfrobot.com/product-2289.html) | `KIT0176` |
| 2 | [Gravity 数字蠕动泵 V2](https://www.dfrobot.com/product-3170.html) | `DFR1261` |
| 1 | [12 V / 1 A 电源适配器](https://www.dfrobot.com/product-3182.html) | `FIT1052` |
| 1 | DC 一分二电源线或分配线束 | — |
| 1 | [迷你磁力搅拌器](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | — |
| 各 1 | 搅拌子、反应容器、固定件、K10 USB-C 电源和线缆 | — |
| 按需 | 软管、接头、线材、端子、缓冲液、滴定剂、样品容器和个人防护用品 | — |

### 物料照片

点击商品照片可打开商品页。搅拌子及其后的配件和耗材均为示例，图中品牌、包装数量和试剂浓度仅供识别。 [图片来源](images/README.md)

| [<img src="images/k10.png" width="142" alt="UNIHIKER K10">](https://www.dfrobot.com/product-2904.html)<br>[UNIHIKER K10 × 1](https://www.dfrobot.com/product-2904.html) | [<img src="images/sen0161.png" width="142" alt="pH 计套件">](https://www.dfrobot.com/product-1025.html)<br>[pH 计套件 × 1](https://www.dfrobot.com/product-1025.html) | [<img src="images/ads1115.png" width="142" alt="ADS1115 采集板">](https://www.dfrobot.com/product-1730.html)<br>[ADS1115 采集板 × 1](https://www.dfrobot.com/product-1730.html) | [<img src="images/kit0176.png" width="142" alt="1 kg 称重套件">](https://www.dfrobot.com/product-2289.html)<br>[1 kg 称重套件 × 1](https://www.dfrobot.com/product-2289.html) |
|:---:|:---:|:---:|:---:|
| [<img src="images/dfr1261.png" width="142" alt="蠕动泵 V2">](https://www.dfrobot.com/product-3170.html)<br>[蠕动泵 V2 × 2](https://www.dfrobot.com/product-3170.html) | [<img src="images/fit1052.png" width="142" alt="12 V 共用电源">](https://www.dfrobot.com/product-3182.html)<br>[12 V 共用电源 × 1](https://www.dfrobot.com/product-3182.html) | [<img src="images/magnetic-stirrer.png" width="142" alt="迷你磁力搅拌器">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582)<br>[迷你磁力搅拌器 × 1](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | [<img src="images/stir-bar.png" width="142" alt="磁力搅拌子">](images/stir-bar.png)<br>磁力搅拌子 |
| [<img src="images/dc-splitter.png" width="142" alt="DC 一分二电源线">](images/dc-splitter.png)<br>DC 一分二电源线 | [<img src="images/usb-c.png" width="142" alt="K10 电源和 USB-C 线">](images/usb-c.png)<br>K10 电源和 USB-C 线 | [<img src="images/beaker.png" width="142" alt="反应容器">](images/beaker.png)<br>反应容器 | [<img src="images/holder.png" width="142" alt="容器固定件">](images/holder.png)<br>容器固定件 |
| [<img src="images/tubing.png" width="142" alt="软管">](images/tubing.png)<br>软管 | [<img src="images/barb.png" width="142" alt="软管接头">](images/barb.png)<br>软管接头 | [<img src="images/wires.png" width="142" alt="杜邦线 / Gravity 线">](images/wires.png)<br>杜邦线 / Gravity 线 | [<img src="images/terminal.png" width="142" alt="接线端子">](images/terminal.png)<br>接线端子 |
| [<img src="images/buffer.png" width="142" alt="pH 校准缓冲液">](images/buffer.png)<br>pH 校准缓冲液 | [<img src="images/titrant.png" width="142" alt="滴定剂">](images/titrant.png)<br>滴定剂 | [<img src="images/bottle.png" width="142" alt="样品容器">](images/bottle.png)<br>样品容器 | [<img src="images/ppe.png" width="142" alt="个人防护用品">](images/ppe.png)<br>个人防护用品 |

---

## 3. 组装与接线

### 3.1 I2C 总线
将 K10 的 SDA、SCL 分别连接到 ADS1115 和电子秤模块。所有地线连通。

```
K10 3.3 V  ──► ADS1115 VCC
K10 GND    ──► ADS1115 GND  ──► 秤 GND ──► Gravity GND
K10 SDA    ──► ADS1115 SDA  ──► 秤 SDA
K10 SCL    ──► ADS1115 SCL  ──► 秤 SCL
```

### 3.2 pH 探头
将电极接到 SEN0161 调理板的 BNC 接口。调理板使用稳定的 5 V 供电，与 ADS1115 共地。先确认模拟输出在 ADS1115 的输入范围内，再接到 A1（`PH_ADC_CHANNEL = 1`）。ADS1115 地址为 `0x49`。

### 3.3 蠕动泵
- **滴定泵**信号线 → `P0`
- **样品泵**信号线 → `P1`
- 两台泵共用一个 FIT1052，使用 DC 一分二线或现有分配线束连接两个电源插孔。Gravity 三芯线连接信号、K10 3.3 V 和 GND。切勿将 12 V 接到 K10 或 Gravity 接口。

### 3.4 电子秤
将反应瓶置于秤盘中央。秤模块地址为 `0x64`。确保称重传感器有轻微预载，空载时能读出稳定的正值。

---

## 4. 首次启动

通过 USB-C 为 K10 供电。约 3 秒后屏幕显示：

```
K10 PH TITRATOR
PH --    MV --
TARGET 7.00 BASE
USED 0.0/75G
REACTOR --
STATE MODE
AP 192.168.4.1
PULSE off  S 0.0/20.0
RESULT 0.00000M
ADC NO  SCALE NO
```

若 `ADC` 或 `SCALE` 持续显示 `NO`，请检查 I2C 接线及设备地址。

K10 会自动创建 WiFi 热点：
- **SSID**：`K10-pH-Titrator`
- **密码**：`12345678`

用手机或电脑连接该热点，打开屏幕上显示的 IP（通常为 `http://192.168.4.1/`）。

首次配置时，请用设备私密标签上的唯一出厂密码登录并设置管理员密码；以后使用管理员密码登录。网页标题栏的语言选择器可在中文和英文之间切换完整界面，并把选择保存在当前浏览器。

---

## 5. 屏幕显示说明

以下是 [esp32sim 仿真记录](SIMULATION.md)中的 4 张 K10 屏幕截图（240 × 320）。 仿真使用内置字体，第 9 行显示运行信息。实机在这一行显示网络地址。

| 开机待命 | 加样暂停 |
| :---: | :---: |
| [![K10 开机待命 · MODE](screenshots/sim-idle.png)](screenshots/sim-idle.png) | [![K10 加样暂停 · PAUSE](screenshots/sim-pause.png)](screenshots/sim-pause.png) |
| 等待选择模式，pH 5.80。 | 已加样 2.3 g，目标 20.0 g。 |

| 紧急停止 | 到达终点 |
| :---: | :---: |
| [![K10 紧急停止 · DONE (Emergency stop)](screenshots/sim-panic.png)](screenshots/sim-panic.png) | [![K10 到达终点 · DONE (Target reached)](screenshots/sim-endpoint.png)](screenshots/sim-endpoint.png) |
| 第 9 行显示 Emergency stop，未生成有效结果。 | pH 达到 7.00，结果为 0.00015。 |

### 逐行读屏

| 行号 | 屏幕示例 | 读法 |
|---:|---|---|
| 1 | `K10 TITRATOR SIM` | 仿真标题。实机显示 `K10 POT TITRATOR`。 |
| 3 | `pH 7.00  mV 7` | 当前 pH 和电极电位（mV）。采集失败时数值显示为 `--`。 |
| 4 | `TARGET 7.00pH RISE` | 目标值、单位和变化方向。`RISE` 表示上升，`FALL` 表示下降。目标也可用 mV 表示。 |
| 5 | `USED 0.3/20g` | 已消耗的滴定剂质量 / 设定上限。 |
| 6 | `REACTOR 20.5g` | 电子秤当前读数。 |
| 8 | `STATE DONE` | 当前阶段。`DONE` 表示本次运行已结束，结束原因可能是达到终点，也可能是急停。 |
| 9 | `Target reached` | 仿真显示运行信息。实机显示 AP 或 STA 及其 IP 地址，例如 `AP 192.168.4.1`。 |
| 11 | `PULSE off  S 20.2/20.0` | `PULSE` 表示滴定泵是否运行，`S` 是已加样品质量 / 目标质量（g）。 |
| 12 | `RESULT 0.00015` | 结果的单位和小数位由所选公式决定。急停示例中的零值不代表有效结果。 |
| 13 | `ADC OK  SCALE OK` | 分别显示 ADC 和电子秤的就绪状态。 |

---

## 6. 工作流程概览

```
[启动] → 设置模式 → 设置目标 → 就绪
                      ↓
                [B] 校准（可选）
                      ↓
                [AB] 开始
                      ↓
            加样品 ──► 稳定 pH ──► 运行中
                                      ↓
                      ┌───────────────┘
                      ↓
                加药（脉冲）──► 静置 ──► 运行中
                      │                        │
                      └──── 达到目标 ──────────┘
                                ↓
                              完成
```

![滴定曲线](../titration_curve.png)

上图为典型的 S 型滴定曲线：接近等当点时曲线斜率极大，连续加药极易过冲。控制器通过 `dpH/dt` 检测该区域，自动采用微脉冲并延长静置时间，确保精确停点在目标 pH。

1. **SetupMode（设置模式）** — 选择酸滴定或碱滴定。
2. **SetupTarget（设置目标）** — 设定终点 pH。
3. **SetupReady（就绪）** — 校准泵（建议）并对电子秤去皮。
4. **SampleFilling（加样品）** — 样品泵持续运行，直到达到设定样品质量。
5. **FilterWarmup（预热/稳定）** — 等待 pH 读数稳定。
6. **Running（运行中）** — 评估 pH 并决定下一次脉冲。
7. **Dosing（加药中）** — 按计算时长运行滴定泵。
8. **Settling（静置中）** — 等待反应平衡后再测 pH。
9. **Done（完成）** — 显示浓度结果。

---

## 7. 分步操作指南

### 7.1 设置模式

**SetupMode**（屏幕显示 `STATE MODE`）：
- 按 **A** 或 **B** 切换 `BASE`（加碱）和 `ACID`（加酸）。
- 按 **AB 短按**确认 → 进入 **SetupTarget**。

**SetupTarget**（屏幕显示 `STATE TARGET`）：
- 按 **A** 目标 pH 减 0.05。
- 按 **B** 目标 pH 加 0.05。
- 按 **AB 短按**确认 → 进入 **SetupReady**。

**SetupReady**（屏幕显示 `STATE READY`）：
- 按 **A** 对电子秤**去皮**（归零）。
- 按 **B** 进入 **Calibrating（校准）**（见 §7.2）。
- 按 **AB 短按****开始滴定**。

### 7.2 蠕动泵校准

校准用于测量每路泵每秒输送多少克液体。数据保存到 Flash，掉电不丢失。

1. 在 **SetupReady** 状态按 **B**。
2. 屏幕显示 `STATE CALIB` 和 `Calib: place bottle + tare`。
3. 将空收集瓶放到秤盘上。校准开始时会自动去皮。
4. 2 秒后，**滴定泵**运行 2 秒。
5. 静置 5 秒后，**样品泵**运行 2 秒。
6. 再静置 5 秒后，系统计算流量并保存。
7. 控制器自动回到 **SetupReady**，状态显示 `Calibration done`。

**取消校准**：校准过程中按 **A**、**B** 或 **AB 短按**即可取消。

> **提示**：更换软管直径、泵头或液体粘度后，建议重新校准。

### 7.3 电子秤去皮

每次滴定前：
1. 将空反应瓶放到秤盘上。
2. 在 **SetupReady** 按 **A**。
3. 状态栏显示 `Tare done`。

### 7.4 开始滴定

在 **SetupReady** 按 **AB 短按**。

控制器进入 **SampleFilling（加样品）**：
- **样品泵**持续运行，直到达到设定样品质量。
- 默认样品量为 `20.0 g`（可通过网页修改）。

样品量达到后：
- 样品泵停止。
- 进入 **FilterWarmup（稳定 pH）**，等待 pH 信号稳定。

pH 稳定后，状态变为 **Running（运行中）**，滴定循环开始。

如果样品已经在反应瓶中，可在网页 Run tab 使用 **Start existing sample（使用已有样品开始）**。此命令跳过 `SampleFilling`，按设置的样品量记录实验并直接进入 `FilterWarmup`。操作前必须确认设置的样品质量与实际样品一致。

### 7.5 滴定过程中

控制器按以下循环自动运行：

1. **Running（运行中）** — 读取 pH，通过 `decideAdaptiveDose` 决定脉冲大小。
2. **Dosing（加药中）** — 滴定泵按脉冲时长运行（25–450 ms）。
3. **Settling（静置中）** — 等待混合和电极响应（6–15 s）。

**您可以**：
- 按 **AB 短按****暂停**。
- 长按 **AB**（约 1.2 秒）**紧急停止**。
- 在网页仪表盘实时监控进度。

### 7.6 滴定结束

出现以下任一条件时，滴定自动停止：

| 条件 | 状态 | 原因 |
|-----------|-------|--------|
| pH 在目标 ±0.05 范围内 | Done | 达到目标 |
| `dpH/dt` 显示过冲趋势 | Done | 达到目标 |
| 滴定剂用量 ≥ 上限 | Done / Error | 质量上限 |
| pH 探头故障 | Error | Bad pH / SENSOR_FAULT |
| 电子秤断开 | Error | Scale error |

**结果显示**：
- 酸碱公式：`C_样品 = C_滴定剂 x V_滴定剂 / V_样品`，单位 mol/L。
- EDTA 硬度公式：`C_EDTA x V_EDTA_mL x 100.0869 x 1000 / V_样品_mL`，以 CaCO3 mg/L 显示。
- 电子秤测得的质量会通过密度换算为体积：`V_滴定剂_mL = (m_滴定剂 - m_空白) / 滴定剂密度`，`V_样品_mL = m_样品 / 样品密度`。两个密度默认都是 `1.000 g/mL`。
- 手动公式：`结果 = (m_滴定剂 - m_空白) × 手动系数 / m_样品`，用于自定义实验。

**结束后**：
- 按 **AB 短按**复位，回到 **SetupMode**。

---

## 8. 网页仪表盘

在浏览器中打开控制器 IP 地址。

| 运行 | 校准 | 手动 |
|-----|------|------|
| ![中文运行页面](screenshots/web-run-cn.png) | ![中文校准页面](screenshots/web-cal-cn.png) | ![中文手动页面](screenshots/web-manual-cn.png) |

| 管理 | 说明 |
|------|------|
| ![中文管理页面](screenshots/web-admin-cn.png) | ![中文说明页面](screenshots/web-guide-cn.png) |

未登录时仍可只读监控和执行 **Emergency stop（紧急停止）**。开始、暂停、复位、校准、手动运行泵、保存设置或上传固件前必须登录。若 30 分钟内没有成功的认证写操作，会话会过期；命令返回 `Unauthorized` 时请重新登录。

### 实时面板
- **Current pH / Current mV** — 根据当前 endpoint 大字体显示 pH 或 mV，有效时为绿色，预热时为黄色。
- 副行显示另一项信号，例如 mV 模式下副行显示 pH。
- **State & status** — 当前状态机阶段。
- **Pump indicator** — 加药时显示 `ON`（黄色），停止时显示 `STOP`（绿色）。

### 数据卡片
- **Target** — 当前 endpoint 的目标值，可能是 pH 或 mV。
- **mV** — 探头电压。
- **Trend** — 投加后信号应上升（RISE）或下降（FALL）。
- **Used** — 已消耗滴定剂质量及进度条。
- **Reactor** — 电子秤当前读数。
- **Sample** — 已加入样品质量。

### Run Data 曲线
- 网页每 2 秒轮询 `/json`，在浏览器内存中记录本次运行数据。
- 曲线默认按当前 endpoint 选择 y 轴：pH 方法显示 pH，mV 方法显示 mV。
- x 轴可选择 `Used g` 或 `Time s`。
- **Clear** 只清空浏览器中的曲线数据，不会改动 K10 设置。
- **Auto EQP** 基于相邻加药点的 `d(signal)/d(used_g)` 计算最大斜率候选等当点，并用黄色线和圆点标记。
- 在 **EDTA hardness** 方法中，固件端也会运行 EQP 追踪器：记录稳定后的 mV-用量点，当 mV 斜率峰值后连续两段回落时自动停止。
- 点击曲线上的某个点可手动修正 EQP；再次点击 **Auto EQP** 会清除手动修正并恢复自动候选点。
- **Suggest Params** 根据当前曲线估算 `Control band`、`Stable delta/s` 和 `Min / Max settle s` 的建议值；它只显示建议，不会自动修改设置。
- **Replay analysis** 可复算当前曲线，或导入此前导出的 Run Record JSON。导入文件仅在当前浏览器内存中读取，不会上传到设备；回放会合并重复加液量、使用三点局部斜率给出 EQP 候选及 `high`、`review` 或 `insufficient` 质量提示。它只用于复核，不会改变已选 EQP、参数、泵或正在进行的实验。
- **Saved records** 会在实验完成或中止后自动保存在当前浏览器的 IndexedDB 中；运行中的记录仍只在内存中，避免高频写入。可从下拉列表加载、导出、打印或删除历史记录；浏览器最多保留最近 50 条。记录不会上传到 K10，清除浏览器站点数据会一并清除这些本地历史。
- **CSV** / **JSON** 将当前曲线数据下载到电脑，K10 不会把曲线写入 flash。
- CSV / JSON 导出会包含当前 EQP 候选点、信号值和最大斜率。
- 刷新网页会清空仍在运行的内存曲线；已结束并保存的历史记录仍会保留，除非清除浏览器站点数据。

### 操作按钮
- **Start / Resume** — 开始或继续滴定。
- **Pause** — 暂停滴定。
- **Tare scale** — 电子秤去皮归零。
- **Reset** — 返回设置模式。
- **Emergency stop** — 立即停止一切。

### Calibration tab
- **Enter ready**：停止两路泵并进入可校准的 READY 状态。
- **Calibrate pumps**：按“滴定泵 2 秒 → 静置 5 秒 → 样品泵 2 秒 → 静置 5 秒”的顺序测量两路泵流量。
- **泵 PWM us**：每个泵保存的运行速度。`1000us` 为原来的较快设置；越接近 `1500us` 越接近停泵中位，速度越慢。修改后请重新执行泵流量校准。
- **Tare scale**：将当前反应器重量作为电子秤基准。
- **Reset pH/mV filter**：重启 pH/mV 采样滤波，用于更换探头或缓冲液后重新稳定读数；它不会改写保存的两点校准。
- **pH/mV Sensor**：填写两种缓冲液的 pH、探头 mV 和 ADS 输入 mV。页面会显示斜率百分比、pH 7 偏移和校准状态，便于判断探头是否需要重新校准。
- **Titrant Standard**：显示当前滴定液和结果公式。滴定液摩尔浓度、空白量和公式在 **Admin** tab 设置；后续可扩展为用基准物质反标定滴定液系数。

### Manual tab
- 手动运行泵时可以临时指定 P0/P1 PWM，用于单独测试速度。这些临时值不会改变已保存默认值；确认合适后在 Calibration 页保存。

### 设置项
- **Method**：pH endpoint、mV endpoint、EDTA hardness 或 Manual method。切换预设时页面会立即填入对应参数。
- **Endpoint**：选择 pH 或 mV 作为控制信号。
- **Signal trend**：投加后信号应上升或下降。
- **Target pH / Target mV**：终点目标值。
- **Control band**：进入控制区后开始减速。
- **Stable delta/s**：静置时判断信号稳定的变化率阈值。
- **Hold s**：达到终点后保持确认时间。

终点保持只使用新的传感器读数。信号进入终点范围后停止加药并开始 Hold 计时；任一新读数退出范围都会清零计时并恢复滴定判断。只有信号在完整 Hold 时段内持续位于终点范围，实验才会完成。
- **Min / Max settle s**：每次加液后的最短/最长静置时间。
- **Max time s**：最长滴定时间保护。
- **Max used g**：安全上限。
- **Sample g**：目标样品质量（默认 20.0 g）。
- **Titrant**：0.01 M NaOH、0.01 M HCl、0.01 M EDTA 或 Manual（自定义摩尔浓度）。
- **Result formula**：酸碱浓度、EDTA 总硬度（mg/L as CaCO3）或手动系数。
- **Blank g**：空白滴定消耗量，计算结果时从滴定剂用量中扣除。
- **Titrant density g/mL / Sample density g/mL**：把称重得到的质量换算为 mL，用于摩尔浓度和 EDTA 硬度计算。水样或近似水溶液可保持 `1.000`。
- **EDTA hardness 自动 EQP**：该方法不再把固定 target mV 作为常规停止条件，而是用 mV 斜率峰值判断等当点；max used 和 max time 仍然作为安全保护。
- **Manual factor**：手动公式使用的换算系数。
- **辅助值保存**：`Manual mol/L`、`Blank g`、密度和 `Manual factor` 按当前 Method 单独保存；修改这些值不会把方法切换成 Manual。
- **WiFi**：STA 的 SSID 和密码。保存后自动重启。

### Guide 参数说明
- **Guide** tab 汇总 Method、Endpoint、Calibration、控制区、静置时间、结果公式、Run Data、EQP 和参数建议的含义与调参方向，适合实验现场快速查阅。

> 页面每 2 秒自动刷新，不会打断表单输入。

---

## 9. OTA 固件更新

### 方式 A：HTTP POST（推荐）

编译完成后，通过网络上传固件：

```bash
python scripts/ota_upload.py ph_titrator/build/ph_titrator.ino.bin --ip DEVICE_IP --token SESSION_TOKEN
```

上传完成后设备自动重启。

CLI 脚本需要当前已认证会话的令牌；网页 **Firmware update（固件更新）** 表单会自动使用当前浏览器会话，日常操作优先使用网页。请勿把令牌写入命令历史、日志、截图或问题记录。PowerShell 等价命令为 `.\scripts\ota_upload.ps1 -Bin firmware.bin -Ip DEVICE_IP -Token SESSION_TOKEN`。

HTTP OTA 在写入固件前会停止并锁定两路泵。更新成功后设备重启进入 SetupMode，不会恢复中断的实验；上传失败或中止后，请使用网页 Reset 复位，无需依赖 A/B 实体按键。

### 方式 B：Arduino OTA（IDE）

控制器通过 mDNS 广播主机名 `k10-ph-titrator`。在 Arduino IDE 中：
1. 选择 **网络端口** → `k10-ph-titrator at 192.168.x.x`
2. 输入密码：`k10ph`
3. 正常上传。

> **注意**：OTA 开始时会自动停泵，确保安全。

---

## 10. 故障排除

| 现象 | 原因 | 解决方法 |
|---------|-------|-----|
| 屏幕显示 `ADC NO` | ADS1115 未识别 | 检查 I2C 接线，确认地址 `0x49` |
| 屏幕显示 `SCALE NO` | 秤模块未识别 | 检查 I2C 接线，确认地址 `0x64` |
| 屏幕显示 `SENSOR_FAULT` | pH 探头卡死在 0 或 1023 | 检查探头接线，重新校准探头 |
| 泵不转 | 无外部电源 | 确认 12 V 供电及共地 |
| 泵一直转 | PWM 信号丢失 | 检查 P0/P1 舵机线 |
| 网页打不开 | IP 错误 | 使用 K10 屏幕上显示的 IP |
| OTA 失败 | 分区太小 | 确保 `partitions.csv` 在 sketch 文件夹中 |
| 结果始终 `0.00000M` | 滴定剂用量或样品量为零 | 确认秤读数正常；确认样品已加入 |
| 滴定过冲 | 静置时间对当前化学反应过短 | 如需可增大 `control_logic.h` 中的静置时间 |

---

## 11. 技术细节

### 11.1 滤波链路

1. **EMA 一阶滤波**（`Ads1115PhSensor` 内）：`filtered = 0.75×旧值 + 0.25×新值` — 抑制单点 ADC 尖峰。
2. **中值截尾平均滤波**（`PhFilter`，窗口 7）：对 7 个原始值排序，去掉最大最小值后取中间 5 个平均 — 在 pH 计算前剔除异常点。

### 11.2 pH 换算

探头毫伏值通过两点校准从 ADS1115 输入映射：
- 碱性标定点：1329.33 mV 输入 → –59 mV 探头 → pH 8.11
- 酸性标定点：2387.33 mV 输入 → 296 mV 探头 → pH 2.14

### 11.3 脉冲加药算法

`decideAdaptiveDose` 每 `SAMPLE_INTERVAL_MS`（2 秒）在 **Running** 状态下调用：

```
若 pH 无效 → 报错
若用量达到上限 → 报错
若已在目标范围内（±0.05）→ 完成
若过冲（dpH/dt 陡峭且已越过目标）→ 完成
若在预测停泵范围内且仍朝终点漂移 → 完成
若斜率陡峭（|dpH/dt| > endpoint 陡峭阈值）→ 25 ms 脉冲，静置 15 s
否则若误差 > controlBand × 3 → 450 ms 脉冲，静置 5 s
否则若误差 > controlBand → 150 ms 脉冲，静置 8 s
否则若误差 > controlBand × 0.33 → 60 ms 脉冲，静置 12 s
否则 → 25 ms 脉冲，静置 15 s
```

控制器会使用每次加药决策返回的静置时间，等待结束后才回到 **Running（运行中）**。静置时间会受到网页设置中的 `Min / Max settle s` 限幅。这个节奏更慢，但能给反应器混合和 pH 电极响应留出时间，减少终点附近过冲。

### 11.4 校准算法

```
流量_gps = (加药后重量 - 加药前重量) / 2.0
pH斜率_% = |(探头mV2 - 探头mV1) / (pH2 - pH1)| / 59.16 × 100
pH7偏移_mV = 探头mV1 + (7.0 - pH1) × 斜率_mV每pH
```

保存到 Preferences 命名空间 `cal`，键名为 `titrant_gps` 和 `sample_gps`。

### 11.5 分区表

本项目使用自定义 16 MB 分区表（`partitions.csv`），包含双 OTA 应用分区（各约 6.5 MB），支持大体积固件更新。

## 12. 认证与生产配置

### 登录与恢复

首位管理员使用私密设备标签上的专属出厂密码登录，然后设置管理员密码。退出会立即使当前会话失效；否则，30 分钟内没有成功的认证写操作时会话失效。忘记密码只能在网页中用出厂标签恢复。恢复会停止两台泵、清除会话和实验数据并进入 `SetupMode`。

控制、设置、恢复、退出和 OTA 都是带认证且仅限 POST 的操作，旧版 GET 集成必须迁移。OTA 请用 Python 的 `--token` 或 PowerShell 的 `-Token` 传入登录会话令牌；令牌通过 `X-Session-Token` 发送，绝不能写入日志。

### USB 管理员密码恢复

如果出厂恢复标签遗失，且无法通过网页恢复，维护人员可以在物理 USB 连接下使用
`unihiker-auth-recovery` 恢复镜像写入新的管理员凭据。该镜像只更新
`auth` Preferences 命名空间，不会清除泵校准、pH 校准、方法参数或 Wi-Fi 设置；它不初始化或驱动任何泵。

恢复镜像成功启动后会在 USB 串口输出 `AUTH_RECOVERY:OK`。必须立即刷回通常的
`unihiker` 固件，之后用新管理员密码登录。恢复构建使用的
`recovery_admin.generated.h` 是本机临时文件，必须保持忽略且在操作完成后删除；密码、盐值、派生哈希和会话令牌都不得写入 Git、串口日志或问题记录。

### 生产与网络安全

生产时按序列号为每台设备生成唯一的头文件/标签对，只将该头文件编译进匹配设备，贴好并保护标签，然后安全删除生成文件。HTTP 在本地网络中仍为明文，不能防御抓包；请使用设备 AP 或可信局域网。

---

*文档版本：对应固件 `codex/ph-titrator` 分支。*
