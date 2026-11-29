**English** | [简体中文](README.zh-CN.md)

# UniOHOS/devices

**Supported Device Registry & Declarative Manifest Index (`devices/<vendor>/<codename>/`)**

> **Early Development & Compliance Sanitization Notice**
>
> UniOHOS is currently under **active early development**. Documentation, interfaces, and repository layouts may undergo major breaking changes and are **not yet considered stable**; please understand the risks before testing or relying on any component.
>
> For open-source license, trademark, and compliance reasons, parts of the code, configurations, and paths in these public repositories have been **sanitized, parameterized, or omitted**, and no proprietary firmware or non-public workarounds are included. Developers building on their own hardware will need to review the source and locally configure, revise, or supplement relevant sections to use them properly. Developers and device porters are warmly welcome to join via Issues, Discussions, and Pull Requests to improve the ecosystem together.

> **Legal & Trademark Notice**
>
> **UniOHOS** is an independent, non-profit open-source community dedicated to OpenHarmony ecosystem porting and multi-platform hardware adaptation.
> 1. **Non-Affiliation**: UniOHOS is **NOT** affiliated with, endorsed by, sponsored by, or authorized by Huawei Technologies Co., Ltd., the OpenAtom Foundation, Xiaomi Corporation, Qualcomm Incorporated, MediaTek Inc., Arm Limited, or any device manufacturer. Product and technology names such as `OpenHarmony`, `HarmonyOS`, `Xiaomi`, `HyperOS`, `XRING`, `Snapdragon`, `Dimensity`, and `Arm` are trademarks of their respective owners and are referenced strictly under **Nominative Fair Use** to describe hardware compatibility and interface specifications.
> 2. **Zero Proprietary Binary Hosting**: UniOHOS and UniOHOS-Devices Git repositories host **ONLY** original open-source source code, build recipes, and documentation. **Zero bytes** of proprietary system images, closed-source shared libraries, closed-source kernel modules, trusted applications, proprietary firmware, or commercial packages are stored, hosted, or redistributed.

---

## Supported Devices

| Vendor | Codename | Model | Form Factor | SoC | Stage | Hardware Matrix | Repositories | Manifest |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Xiaomi** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 4 (Daily-Driver Ready)** | [Hardware Matrix](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.md) | [`xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

---

## Directory Hierarchy Standard

Every supported device receives its own two-level directory **`devices/<vendor>/<codename>/`** containing:
- `device.yaml` — Declarative device manifest validated against [`UniOHOS/builder/schemas/device.schema.json`](https://github.com/UniOHOS/builder/blob/main/schemas/device.schema.json), including `soc.bsp_repo`, `soc.kernel_repo`, `soc.bsp_profile`, optional `soc.device_overlay_repo`, `kernel.dtbo_target`, and `compatibility` minimum versions.
- `capabilities.json` — Hardware capability toggles consumed by `UniOHOS/core/device-parts/control-center`.
- `tier0-preload.txt` — Critical library list eligible for `64KB` alignment during EROFS packing.
- `README.md` & `README.zh-CN.md` — Bilingual device summary, hardware-matrix link, and local validation commands.

### Adding a Sibling Device on an Existing SoC

Multiple devices sharing the same SoC (such as phones and tablets sharing `xiaomi-xring-o1`) **each get their own directory** here (`devices/xiaomi/dijun/`, `devices/xiaomi/<tablet-codename>/`) while pointing to the **shared** `UniOHOS-Devices/<vendor>-<soc>-bsp` (via distinct `bsp_profile` or optional `device_overlay_repo`) and `UniOHOS-Devices/<vendor>-<soc>-kernel` (via distinct `dtbo_target`).

## Local Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## License

Licensed under the [Apache License, Version 2.0](LICENSE).
