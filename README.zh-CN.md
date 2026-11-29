[English](README.md) | **简体中文**

# UniOHOS/devices

**UniOHOS 设备索引与声明式机型档案仓（按 `devices/<厂商>/<代号>/` 二级目录管理）**

> **开发阶段、合规脱敏说明与共建邀请**
>
> 当前项目仍处于**早期积极完善阶段**，相关文档、接口与仓库结构后续可能会发生重大变更，暂不具备生产稳定性，使用前请充分知悉相关风险。
>
> 同时，出于开源许可证、第三方商标与合规性考虑，公开仓库中的部分代码、配置与路径已作**脱敏、参数化或裁剪处理**，不包含任何闭源固件或不适合公开托管的内容；开发者在自有设备上构建或适配时，需结合自身环境阅读相关代码并自行修订、配置或补充后方可正常使用。十分欢迎各位开发者通过 Issue、Discussions 与 Pull Request 积极加入 UniOHOS，一起完善各模块与更多机型支持。

> **法律与商标非官方免责声明**
>
> **UniOHOS** 是面向鸿蒙生态移植开发与多硬件平台适配的独立非营利开源技术社区。
> 1. **非官方声明**：本社区与华为技术有限公司（Huawei）、开放原子开源基金会（OpenAtom Foundation）、小米科技有限责任公司（Xiaomi）、高通（Qualcomm）、联发科（MediaTek）、Arm Limited 或任何终端制造商**均无隶属、合作、授权或官方背书关系**。文档中提及的 `OpenHarmony`、`HarmonyOS`、`鸿蒙`、`Xiaomi`、`HyperOS`、`XRING`、`玄戒`、`Snapdragon`、`Dimensity` 等名称均为各自权利人的商标，此处仅依据商标法「指示性合理使用（Nominative Fair Use）」原则客观描述兼容硬件与接口规格。
> 2. **零专有二进制托管原则**：`UniOHOS` 与 `UniOHOS-Devices` 旗下所有 Git 源码仓库仅存放原创开源代码、构建配方与文档；**绝不存储、托管或再分发任何提取自商业零售设备的专有系统镜像、闭源动态库、闭源内核模块、可信应用、闭源固件或商业应用包**。

---

## 已支持设备

| 生产厂商 | 设备代号 | 机型名称 | 形态 | 芯片平台 | 工程状态 | 硬件驱动状态 | 相关仓库 | 机型档案 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **小米** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 4（日常可用）** | [按设备树查看](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.zh-CN.md) | [`xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

---

## 二级目录与机型档案规范

每台已接入设备都在 **`devices/<厂商>/<代号>/`** 下拥有独立目录，收录 5 份纯文本档案：
- `device.yaml`：声明式机型总表（依据 [`UniOHOS/builder/schemas/device.schema.json`](https://github.com/UniOHOS/builder/blob/main/schemas/device.schema.json) 校验），指向对应 `bsp_repo`、`kernel_repo`、`bsp_profile`（或可选外部 `device_overlay_repo`）、`dtbo_target` 以及所兼容的 `UniOHOS/core` 与 `UniOHOS/builder` 最低版本号。
- `capabilities.json`：硬件能力开关表，供系统控制中心动态读取。
- `tier0-preload.txt`：EROFS 打包时可按 `64KB` 边界对齐的高频核心库清单。
- `README.md` 与 `README.zh-CN.md`：中英双语机型说明、硬件驱动总表入口与本地配方校验命令。

### 同芯片多机型如何登记

使用同款芯片的不同设备（如共享同款芯片的手机与平板）在本仓库中**各自拥有独立的二级目录**（如 `devices/xiaomi/dijun/`、`devices/xiaomi/<代号>/`），同时指向共享的 `UniOHOS-Devices/<厂商>-<芯片>-bsp`（通过二级 `bsp_profile` 或独立覆盖仓 `device_overlay_repo` 区分板级配置）与 `UniOHOS-Devices/<厂商>-<芯片>-kernel`（通过不同的 `dtbo_target` 区分设备树），零分支分叉、零代码拷贝。

## 本地自动化校验

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## 开源许可证

采用 [Apache License, Version 2.0](LICENSE) 开源发布。
