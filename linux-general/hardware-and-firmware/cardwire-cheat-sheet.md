# Cardwire Cheat Sheet

Commands for switching GPU modes with cardwire on hybrid-graphics laptops and checking that the dGPU is really powered off.

## Core Commands

- **Switch to Integrated Mode (Max Battery):**

```bash
cardwire set integrated
```

- **Switch to Smart Mode (Dynamic/Optimal Performance):**

```bash
cardwire set smart
```

- **Switch to Hybrid Mode (Standard Offloading):**

```bash
cardwire set hybrid
```

- **Switch to Manual Mode (Manual Control):**

```bash
cardwire set manual
```

- **Check Current Status:**

```bash
cardwire get
```

## Hardware Verification

- **Check NVIDIA Power State:**

```bash
cat /sys/bus/pci/devices/0000:01:00.0/power_state
```

_(Expected output is `D3cold` when the GPU is successfully powered off)._

## Related guides

- [ASUS ROG Zephyrus G15 Setup Guide for Fedora KDE](../../fedora/asus-rog-fedora-setup.md)
- [asusctl Cheat Sheet (ASUS ROG)](asusctl-cheat-sheet.md)
- [NVIDIA GPU and CUDA Monitoring Cheat Sheet](nvidia-cuda-monitoring-cheat-sheet.md)
