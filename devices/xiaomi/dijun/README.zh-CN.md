[English](README.md) | **简体中文**

# Xiaomi 15S Pro（`dijun`）— Stage 3（硬件适配中）

**Xiaomi 15S Pro（`dijun`，小米玄戒 `XRING O1`）** 的机型声明档案与能力索引。

## 对应芯片实现仓（`UniOHOS-Devices`）

- **用户态硬件适配仓**：[`UniOHOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp)（`profiles/xiaomi/dijun/`）
- **硬件与驱动状态总表**：[按设备树查看完整硬件与驱动状态](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.zh-CN.md)
- **内核与设备树仓**：[`UniOHOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel)（`main` @ `v0.1.0`）

## 本目录文件说明

- [`device.yaml`](device.yaml)：声明式机型配置清单，依据 `UniOHOS/builder/schemas/device.schema.json` 校验。
- [`capabilities.json`](capabilities.json)：硬件功能开关声明，供系统控制中心动态读取。
- [`tier0-preload.txt`](tier0-preload.txt)：EROFS 打包时可按 `64KB` 边界对齐的高频核心库清单。

## 本地配方自检

```bash
uniohos-builder validate-device devices/xiaomi/dijun/device.yaml
uniohos-builder byof-plan --device devices/xiaomi/dijun/device.yaml --dry-run
```
