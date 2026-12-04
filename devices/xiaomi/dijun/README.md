**English** | [简体中文](README.zh-CN.md)

# Xiaomi 15S Pro (`dijun`) — Stage 3 (Hardware Adaptation)

Device manifest and capability index for **Xiaomi 15S Pro (`dijun`, Xiaomi `XRING O1`)**.

## Related Repositories (`UniOHOS-Devices`)

- **Hardware Adaptation**: [`UniOHOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp) (`profiles/xiaomi/dijun/`)
- **Hardware & Driver Matrix**: [DeviceTree Hardware & Driver Status](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.md)
- **Kernel & DeviceTree**: [`UniOHOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) (`main` @ `v0.1.0`)

## Files in This Directory

- [`device.yaml`](device.yaml): Declarative device manifest validated against `UniOHOS/builder/schemas/device.schema.json`.
- [`capabilities.json`](capabilities.json): Hardware feature flags consumed by the system control center.
- [`tier0-preload.txt`](tier0-preload.txt): Critical shared libraries eligible for `64KB` alignment during EROFS packing.

## Local Recipe Validation

```bash
uniohos-builder validate-device devices/xiaomi/dijun/device.yaml
uniohos-builder byof-plan --device devices/xiaomi/dijun/device.yaml --dry-run
```
