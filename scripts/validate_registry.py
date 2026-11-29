#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Zero-dependency registry validator for UniOHOS/devices (devices/<vendor>/<codename>/)."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any


def _parse_scalar(val: str) -> Any:
    val = val.strip()
    if not val:
        return ""
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    low = val.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        return float(val) if "." in val else int(val)
    except ValueError:
        return val


def _load_simple_yaml(path: Path) -> dict[str, Any]:
    lines: list[tuple[int, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        no_comment = raw.split("#", 1)[0].rstrip()
        if not no_comment.strip() or no_comment.strip() == "---":
            continue
        lines.append((len(no_comment) - len(no_comment.lstrip(" ")), no_comment.strip()))

    def parse(pos: int, base: int) -> tuple[Any, int]:
        if pos >= len(lines):
            return {}, pos
        if lines[pos][1].startswith("- "):
            arr: list[Any] = []
            while pos < len(lines) and lines[pos][0] >= base and lines[pos][1].startswith("- "):
                arr.append(_parse_scalar(lines[pos][1][2:].strip()))
                pos += 1
            return arr, pos
        obj: dict[str, Any] = {}
        while pos < len(lines) and lines[pos][0] >= base and not lines[pos][1].startswith("- "):
            ind, txt = lines[pos]
            if ":" not in txt:
                break
            k, rest = txt.split(":", 1)
            pos += 1
            if rest.strip():
                obj[k.strip()] = _parse_scalar(rest)
            elif pos < len(lines) and lines[pos][0] > ind:
                val, pos = parse(pos, lines[pos][0])
                obj[k.strip()] = val
            else:
                obj[k.strip()] = {}
        return obj, pos

    data, _ = parse(0, 0)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected mapping")
    return data


def validate_all(root: Path) -> int:
    devices_root = root / "devices"
    if not devices_root.is_dir():
        print("FAIL: missing devices/ directory", file=sys.stderr)
        return 1

    errors: list[str] = []
    checked = 0
    for vendor_dir in sorted(p for p in devices_root.iterdir() if p.is_dir()):
        vendor_slug = vendor_dir.name
        if not re.match(r"^[a-z0-9-]+$", vendor_slug):
            errors.append(f"invalid_vendor_slug:{vendor_slug}")
        for dev_dir in sorted(p for p in vendor_dir.iterdir() if p.is_dir()):
            checked += 1
            codename = dev_dir.name
            rel = dev_dir.relative_to(root).as_posix()
            for req in ("device.yaml", "capabilities.json", "tier0-preload.txt", "README.md", "README.zh-CN.md"):
                if not (dev_dir / req).is_file():
                    errors.append(f"{rel}: missing required file {req}")
            dy = dev_dir / "device.yaml"
            if dy.is_file():
                rec = _load_simple_yaml(dy)
                dev = rec.get("device", {})
                if str(dev.get("vendor", "")).lower() != vendor_slug:
                    errors.append(f"{rel}: device.vendor ({dev.get('vendor')}) != dir vendor ({vendor_slug})")
                if dev.get("codename") != codename:
                    errors.append(f"{rel}: device.codename ({dev.get('codename')}) != dir codename ({codename})")
                if rec.get("engineering_stage") not in {"stage-0", "stage-1", "stage-2", "stage-3", "stage-4"}:
                    errors.append(f"{rel}: engineering_stage must be one of stage-0..stage-4")
                if rec.get("byof_inputs", {}).get("zero_remote_blobs") is not True:
                    errors.append(f"{rel}: byof_inputs.zero_remote_blobs must be true")
                if rec.get("selinux", {}).get("zero_neverallow") is not True:
                    errors.append(f"{rel}: selinux.zero_neverallow must be true")
                soc = rec.get("soc", {})
                if not str(soc.get("bsp_repo", "")).startswith("UniOHOS-Devices/"):
                    errors.append(f"{rel}: soc.bsp_repo must point to UniOHOS-Devices/*")
                if not str(soc.get("kernel_repo", "")).startswith("UniOHOS-Devices/"):
                    errors.append(f"{rel}: soc.kernel_repo must point to UniOHOS-Devices/*")
                compat = rec.get("compatibility", {})
                if not compat.get("core_min_version") or not compat.get("builder_min_version"):
                    errors.append(f"{rel}: compatibility.core_min_version and builder_min_version required")
            cj = dev_dir / "capabilities.json"
            if cj.is_file():
                caps = json.loads(cj.read_text(encoding="utf-8"))
                if caps.get("codename") != codename:
                    errors.append(f"{rel}: capabilities.json codename mismatch")

    if checked == 0:
        errors.append("no_devices_registered")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"UNIOHOS_DEVICES_REGISTRY_PASS devices={checked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_all(Path(__file__).resolve().parents[1]))
