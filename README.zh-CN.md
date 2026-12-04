[English](README.md) | **简体中文**

# UniOHOS/devices

**UniOHOS 设备索引与声明式机型档案仓（按 `devices/<厂商>/<代号>/` 二级目录管理）**

> **开发阶段与合规说明**：UniOHOS 处于早期迭代阶段，接口与目录结构仍可能调整。公开仓库仅存放开源代码、构建配方与文档，不托管任何闭源固件或商业预编译镜像；完整合规与非官方关联说明见 [`LEGAL.zh-CN.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 已登记设备

| 生产厂商 | 设备代号 | 机型名称 | 形态 | 芯片平台 | 工程状态 | 硬件驱动状态 | 相关仓库 | 机型档案 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **小米** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 3（硬件适配中）** | [按设备树查看](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.zh-CN.md) | [`xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

### 适配推进中（待提交档案登记）

- **华为擎云 L420x**（`laptop`，`hisilicon-kirin9000c`，**Stage 1 基础可启动**）：已在 [`hisilicon-kirin9000c-bsp`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-bsp) 与 [`hisilicon-kirin9000c-kernel`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-kernel) 建立初始仓库结构，正在整理上传首批代码。

---

## 二级目录与机型档案规范

每台已登记设备都在 **`devices/<厂商>/<代号>/`** 下拥有独立目录，包含 5 份纯文本文件：
- `device.yaml`：声明式机型总表（依据 [`UniOHOS/builder/schemas/device.schema.json`](https://github.com/UniOHOS/builder/blob/main/schemas/device.schema.json) 校验），指向对应 `bsp_repo`、`kernel_repo`、`bsp_profile`（或可选外部 `device_overlay_repo`）、`dtbo_target` 以及所兼容的 `UniOHOS/core` 与 `UniOHOS/builder` 最低版本号。
- `capabilities.json`：硬件能力开关表，供系统控制中心动态读取。
- `tier0-preload.txt`：EROFS 打包时可按 `64KB` 边界对齐的高频核心库清单。
- `README.md` 与 `README.zh-CN.md`：中英双语机型说明、硬件驱动总表入口与本地配方校验命令。

### 同芯片多机型如何登记

使用同款芯片的不同设备在本仓库中**各自拥有独立的二级目录**（如 `devices/<厂商>/<代号>/`），同时指向共享的 `UniOHOS-Devices/<厂商>-<芯片>-bsp`（通过 `bsp_profile` 或独立覆盖仓 `device_overlay_repo` 区分板级配置）与 `UniOHOS-Devices/<厂商>-<芯片>-kernel`（通过不同的 `dtbo_target` 区分设备树），无需分叉仓库或复制代码。

## 本地自动化校验

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## 开源许可证与合规

- 采用 [Apache License, Version 2.0](LICENSE) 开源发布。
- **开源合规与贡献**：仅接收纯文本源码与配置（不含任何闭源固件或编译二进制），提交须附带 DCO 1.1 签名（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.zh-CN.md) 与 [`CONTRIBUTING.zh-CN.md`](https://github.com/UniOHOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。
- **非官方声明**：本项目为独立开源社区维护，与各芯片及终端厂商无隶属或背书关系，文中品牌名称仅用于硬件兼容说明。
