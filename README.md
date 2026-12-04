**English** | [简体中文](README.zh-CN.md)

# UniOHOS/devices

**Supported Device Registry & Declarative Manifest Index (`devices/<vendor>/<codename>/`)**

> **Early Development & Compliance**: UniOHOS is under active development and interfaces may change. Public repositories contain source code, recipes, and documentation only (no proprietary firmware or prebuilt commercial images); see [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) for full compliance and non-affiliation terms.

---

## Registered Devices

| Vendor | Codename | Model | Form Factor | SoC | Stage | Hardware Matrix | Repositories | Manifest |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Xiaomi** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 3 (Hardware Adaptation)** | [Hardware Matrix](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.md) | [`xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

### Active Bring-up (Registration Pending)

- **Huawei Qingyun L420x** (`laptop`, `hisilicon-kirin9000c`, **Stage 1: Minimal Boot**): Repository layout bootstrapped in [`hisilicon-kirin9000c-bsp`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-bsp) and [`hisilicon-kirin9000c-kernel`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-kernel) while initial sources are being organized.

---

## Directory Hierarchy Standard

Every registered device receives a two-level directory **`devices/<vendor>/<codename>/`** containing:
- `device.yaml` — Declarative device manifest validated against [`UniOHOS/builder/schemas/device.schema.json`](https://github.com/UniOHOS/builder/blob/main/schemas/device.schema.json), including `soc.bsp_repo`, `soc.kernel_repo`, `soc.bsp_profile`, optional `soc.device_overlay_repo`, `kernel.dtbo_target`, and `compatibility` minimum versions.
- `capabilities.json` — Hardware capability toggles consumed by `UniOHOS/core/device-parts/control-center`.
- `tier0-preload.txt` — Critical library list eligible for `64KB` alignment during EROFS packing.
- `README.md` & `README.zh-CN.md` — Bilingual device summary, hardware-matrix link, and local validation commands.

### Adding a Sibling Device on an Existing SoC

Multiple devices sharing the same SoC **each get their own directory** here (`devices/<vendor>/<codename>/`) while pointing to the shared `UniOHOS-Devices/<vendor>-<soc>-bsp` (via distinct `bsp_profile` or optional `device_overlay_repo`) and `UniOHOS-Devices/<vendor>-<soc>-kernel` (via distinct `dtbo_target`).

## Local Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## License & Compliance

- Licensed under the [Apache License, Version 2.0](LICENSE).
- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/UniOHOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: Independent open-source community, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.
