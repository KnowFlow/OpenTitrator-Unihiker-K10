# K10 pH 滴定仪 — 物料清单

[English](BOM.md) · [项目说明](../README_CN.md) · [使用说明书](MANUAL_CN.md)

修订日期：2026-12-24

本清单对应 1 台参考版本滴定仪，不含备件和实验室日常耗材。下表中的每一项 DFRobot 物料均给出了官方 SKU 和 DFRobot 官方链接。

## DFRobot 物料

| 数量 | 用途 | DFRobot 产品 | SKU | 官方链接 |
|---:|---|---|---|---|
| 1 | 主控制器、屏幕和 Wi-Fi | UNIHIKER K10 | `DFR0992-EN`（DFR0992 系列） | [DFRobot 官方产品页](https://www.dfrobot.com/product-2904.html) |
| 1 | pH 测量 | Gravity 实验室级模拟 pH 计套件 | `SEN0161` | [产品页](https://www.dfrobot.com/product-1025.html) |
| 1 | 16 位 pH 信号采集 | Gravity: ADS1115 16-Bit ADC Module | `DFR0553` | [DFRobot 官方产品页](https://www.dfrobot.com/product-1730.html) |
| 1 | 反应器质量测量 | Gravity: I2C 1 kg Weight Sensor Kit (HX711) | `KIT0176` | [DFRobot 官方产品页](https://www.dfrobot.com/product-2289.html) |
| 2 | 滴定剂和样品输送 | Gravity 数字蠕动泵 V2 | `DFR1261` | [产品页](https://www.dfrobot.com/product-3170.html) |
| 1 | 两台蠕动泵共用电源 | 12 V / 1 A 电源适配器（DC 5.5 × 2.1 mm） | `FIT1052` | [产品页](https://www.dfrobot.com/product-3182.html) |

K10 的销售 SKU 可能带地区后缀。当前 DFRobot 国际站产品页使用 `DFR0992-EN`，硬件系列和机械模型中也可能标记为 `DFR0992`。

## 其他必需物料

| 数量 | 物料 | 选型说明 |
|---:|---|---|
| 1 | [迷你磁力搅拌器](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) | 淘宝规格 ID `5964112535582`。请确认所选规格是否含搅拌子，未附带时另配 1 枚。 |
| 1 | DC 5.5 × 2.1 mm 一分二电源线 | 连接两个泵的电源插孔。已有分配线束时无需另购。 |
| 1 | K10 用 USB-C 电源和线缆 | 使用稳定且适合 K10 的电源；不要使用 K10 给蠕动泵供电。 |
| 1 | 反应容器及固定件 | 应适配 KIT0176 秤台，且总质量不超过 1 kg 量程。 |
| 按需 | 软管、接头、杜邦/Gravity 线和接线端子 | 按实际管路长度补购。 |
| 按需 | 缓冲液、滴定剂、样品容器和个人防护用品 | 根据实际分析方法选择。 |

## 产品照片

| [DFRobot SEN0161 pH 计套件](https://www.dfrobot.com/product-1025.html) | [迷你磁力搅拌器（淘宝商品图）](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) |
|:---:|:---:|
| [<img src="images/sen0161.png" width="260" alt="SEN0161 电极、调理板和连接线">](https://www.dfrobot.com/product-1025.html) | [<img src="images/magnetic-stirrer.png" width="260" alt="带调速旋钮的迷你磁力搅拌器">](https://item.taobao.com/item.htm?id=921970157940&skuId=5964112535582) |

## 采购与供电说明

- `SEN0161` 已含电极、BNC 调理板和模拟信号线。调理板使用 5 V 供电。确认输出在 ADS1115 输入范围内，再用两种缓冲液校准。
- `KIT0176` 套件内含称重传感器、信号板、亚克力结构、紧固件和 1 根 Gravity I2C 线。
- 每套 DFR1261 含电机和驱动板、泵头（含 BPT 泵管和两个接头）、Gravity 三芯线、1 m 硅胶管和 10 mL 量筒。电源另购。
- 两台泵共用一个 FIT1052，使用 DC 一分二线或现有分配线束连接两个电源插孔。Gravity 三芯线连接信号、K10 3.3 V 和 GND。切勿将 12 V 接到 K10 或 Gravity 接口。
- 每台泵的电机额定功率为 6 W，FIT1052 额定输出为 12 W。参考配置采用两泵交替运行。若需同时运行，请先实测启动和带载电流，确认供电余量。
- SKU、地区供货状态和包装内容可能变化；批量采购前请以所链接的 DFRobot 官方页面为准。
