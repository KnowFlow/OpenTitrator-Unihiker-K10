# K10 pH 滴定仪 — 物料清单

[English](BOM.md) · [项目说明](../README_CN.md) · [使用说明书](MANUAL_CN.md)

修订日期：2026-12-24

本清单对应 1 台参考版本滴定仪，备件和日常耗材按需准备。下表中的每一项 DFRobot 物料均给出了官方 SKU 和 DFRobot 官方链接。

## 产品照片

点击商品照片可打开商品页。通用配件和耗材均为示例，图中品牌、包装数量和试剂浓度仅供识别。 [图片来源](images/README.md)

### DFRobot 物料

| 照片 | 数量 | 产品 | SKU | 用途 |
|:---:|---:|---|---|---|
| [<img src="images/k10.png" width="115" alt="UNIHIKER K10">](https://www.dfrobot.com/product-2904.html) | 1 | [UNIHIKER K10](https://www.dfrobot.com/product-2904.html) | `DFR0992-EN`（DFR0992 系列） | 主控制器、屏幕和 Wi-Fi |
| [<img src="images/sen0161.png" width="115" alt="pH 计套件">](https://www.dfrobot.com/product-1025.html) | 1 | [Gravity 实验室级模拟 pH 计套件](https://www.dfrobot.com/product-1025.html) | `SEN0161` | pH 测量 |
| [<img src="images/ads1115.png" width="115" alt="ADS1115 采集板">](https://www.dfrobot.com/product-1730.html) | 1 | [Gravity: ADS1115 16-Bit ADC Module](https://www.dfrobot.com/product-1730.html) | `DFR0553` | 16 位 pH 信号采集 |
| [<img src="images/kit0176.png" width="115" alt="1 kg 称重套件">](https://www.dfrobot.com/product-2289.html) | 1 | [Gravity: I2C 1 kg Weight Sensor Kit (HX711)](https://www.dfrobot.com/product-2289.html) | `KIT0176` | 反应器质量测量 |
| [<img src="images/dfr1261.png" width="115" alt="蠕动泵 V2">](https://www.dfrobot.com/product-3170.html) | 2 | [Gravity 数字蠕动泵 V2](https://www.dfrobot.com/product-3170.html) | `DFR1261` | 滴定剂和样品输送 |
| [<img src="images/fit1052.png" width="115" alt="12 V 共用电源">](https://www.dfrobot.com/product-3182.html) | 1 | [12 V / 1 A 电源适配器（DC 5.5 × 2.1 mm）](https://www.dfrobot.com/product-3182.html) | `FIT1052` | 两台蠕动泵共用电源 |

K10 的销售 SKU 可能带地区后缀。当前 DFRobot 国际站产品页使用 `DFR0992-EN`，硬件系列和机械模型中也可能标记为 `DFR0992`。

### 其他必需物料

| 照片 | 数量 | 物料 | 选型说明 |
|:---:|---:|---|---|
| [<img src="images/magnetic-stirrer.png" width="115" alt="迷你磁力搅拌器">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | 1 | [迷你磁力搅拌器](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | 淘宝规格 ID `5964112535582`。请确认所选规格是否含搅拌子，未附带时另配 1 枚。 |
| [<img src="images/stir-bar.png" width="110" alt="磁力搅拌子">](images/stir-bar.png) | 1 | 磁力搅拌子 | 若搅拌器已附带，无需另购。 |
| [<img src="images/dc-splitter.png" width="110" alt="DC 一分二电源线">](images/dc-splitter.png) | 1 | DC 一分二电源线 | DC 5.5 × 2.1 mm，一母转两公。已有分配线束时无需另购。 |
| [<img src="images/usb-c.png" width="110" alt="K10 电源和 USB-C 线">](images/usb-c.png) | 1 | K10 电源和 USB-C 线 | 为 K10 单独供电。不要使用 K10 给泵供电。 |
| [<img src="images/beaker.png" width="110" alt="反应容器">](images/beaker.png) | 1 | 反应容器 | 尺寸应适配 KIT0176 秤台。容器、液体和其他承载物总质量不得超过 1 kg。 |
| [<img src="images/holder.png" width="110" alt="容器固定件">](images/holder.png) | 1 | 容器固定件 | 按容器与秤台选配。图示为夹具示例，称量时避免外部支架分担容器重量。 |

### 管路与接线（示例）

| 照片 | 数量 | 物料 | 选型说明 |
|:---:|---:|---|---|
| [<img src="images/tubing.png" width="110" alt="软管">](images/tubing.png) | 按需 | 软管 | 每套泵含 1 m 硅胶管。按实际管路长度和介质补配。 |
| [<img src="images/barb.png" width="110" alt="软管接头">](images/barb.png) | 按需 | 软管接头 | 泵头已含两个接头。额外接头应匹配管径。 |
| [<img src="images/wires.png" width="110" alt="杜邦线 / Gravity 线">](images/wires.png) | 按需 | 杜邦线 / Gravity 线 | 先核对各套件的随附线材，再按接口和长度补配。 |
| [<img src="images/terminal.png" width="110" alt="接线端子">](images/terminal.png) | 按需 | 接线端子 | 按实际线径与接线方式选用。 |

### 实验耗材与防护用品（示例）

| 照片 | 数量 | 物料 | 选型说明 |
|:---:|---:|---|---|
| [<img src="images/buffer.png" width="110" alt="pH 校准缓冲液">](images/buffer.png) | 按需 | pH 校准缓冲液 | 按校准方法选择两种缓冲液。 |
| [<img src="images/titrant.png" width="110" alt="滴定剂">](images/titrant.png) | 按需 | 滴定剂 | 种类和浓度由分析方法决定。 |
| [<img src="images/bottle.png" width="110" alt="样品容器">](images/bottle.png) | 按需 | 样品容器 | 按样品性质和所需体积选用。 |
| [<img src="images/ppe.png" width="110" alt="个人防护用品">](images/ppe.png) | 按需 | 个人防护用品 | 图示为护目镜和手套。根据试剂安全数据表选择防护用品。 |

## 采购与供电说明

- `SEN0161` 已含电极、BNC 调理板和模拟信号线。调理板使用 5 V 供电。确认输出在 ADS1115 输入范围内，再用两种缓冲液校准。
- `KIT0176` 套件内含称重传感器、信号板、亚克力结构、紧固件和 1 根 Gravity I2C 线。
- 每套 DFR1261 含电机和驱动板、泵头（含 BPT 泵管和两个接头）、Gravity 三芯线、1 m 硅胶管和 10 mL 量筒。电源另购。
- 两台泵共用一个 FIT1052，使用 DC 一分二线或现有分配线束连接两个电源插孔。Gravity 三芯线连接信号、K10 3.3 V 和 GND。切勿将 12 V 接到 K10 或 Gravity 接口。
- 每台泵的电机额定功率为 6 W，FIT1052 额定输出为 12 W。参考配置采用两泵交替运行。若需同时运行，请先实测启动和带载电流，确认供电余量。
- SKU、地区供货状态和包装内容可能变化；批量采购前请以所链接的 DFRobot 官方页面为准。
