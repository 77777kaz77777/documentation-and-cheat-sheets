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

- **Check Current Mode:**

```bash
cardwire get
```

- **List Detected GPUs and Their IDs:**

```bash
cardwire list
```

A mode change only affects apps started afterwards. Restart apps that already use the dGPU.

## Hardware Verification

- **Check the Power State of GPU 1 (ID from `cardwire list`):**

```bash
cardwire gpu 1 --power
```

- **Show What Is Using GPU 1:**

```bash
cardwire gpu 1 --lsof
```

- **Check NVIDIA Power State Without cardwire:**

```bash
cat /sys/bus/pci/devices/0000:01:00.0/power_state
```

_(Expected output is `D3cold` when the GPU is successfully powered off)._

## Related guides

- [ASUS ROG Zephyrus G15 Setup Guide for Fedora KDE](../../fedora/asus-rog-fedora-setup.md)
- [asusctl Cheat Sheet (ASUS ROG)](asusctl-cheat-sheet.md)
- [NVIDIA GPU and CUDA Monitoring Cheat Sheet](nvidia-cuda-monitoring-cheat-sheet.md)
