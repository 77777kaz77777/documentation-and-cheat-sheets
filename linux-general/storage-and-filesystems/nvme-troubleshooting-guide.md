# NVMe Unsafe Shutdown Troubleshooting Guide

Diagnose and stop the rising "unsafe shutdowns" count on NVMe drives caused by s2idle suspend.

## Overview

SMART data from both the Kingston (SNV2S500G) and Western Digital (WD PC SN735) NVMe drives shows excellent overall physical health (low wear, zero media errors). However, both drives have recorded an abnormally high number of **Unsafe Shutdowns** (e.g., 5,878 on the Kingston and 9,879 on the WD).

## Root Cause: S2Idle Suspend State

An "Unsafe Shutdown" is recorded when power to the NVMe controller drops before the kernel sends a flush/shutdown command.

Running `cat /sys/power/mem_sleep` returned `[s2idle]`, which indicates the system uses Modern Standby (Suspend-to-Idle) and the platform firmware does not expose standard ACPI S3 (`deep`) sleep to the operating system.

During `s2idle`, the kernel suspends PCIe links while the NVMe drives are in lower Autonomous Power State Transitions (APST). Because the controller does not receive a complete power-down flush command before link teardown, it registers every sleep/wake cycle as an unsafe shutdown.

---

## Solutions

### Solution 1: Disable NVMe APST Latency Transitions (Recommended)

Disabling ultra-low power APST transitions prevents the NVMe controller from entering sleep states that fail to flush properly during `s2idle`.

**Step 1: Apply Parameter via `grubby`**
Run the following command in the terminal to apply `nvme_core.default_ps_max_latency_us=0` across all installed kernels on Fedora:

```bash
sudo grubby --update-kernel=ALL --args="nvme_core.default_ps_max_latency_us=0"
```

**Step 2: Check the argument will persist**
On Fedora, `grubby --update-kernel=ALL` also writes the argument to `GRUB_CMDLINE_LINUX` in `/etc/default/grub`, so kernels installed later get it too. There is no need to edit that file or run `grub2-mkconfig`. Confirm both places:

```bash
sudo grubby --info=ALL | grep '^args'
grep GRUB_CMDLINE_LINUX /etc/default/grub
```

Both should include `nvme_core.default_ps_max_latency_us=0`.

**Step 3: Reboot**
Restart your system for the changes to take effect:

```bash
sudo reboot
```

### Solution 2: Enable ACPI S3 (`deep`) in BIOS/UEFI

If you prefer traditional S3 sleep over `s2idle`, you can check if your system's motherboard firmware allows enabling it:

1. Reboot into your UEFI/BIOS setup.
2. Navigate to **Advanced** or **Power Management**.
3. Look for options labeled **"Sleep State"**, **"OS Sleep Mode"**, or **"Block Sleep State"**.
4. Change the setting from **"Windows 10 / Modern Standby"** to **"Linux / S3"** (or similar).
5. Save changes and boot back into the OS.

To verify if `deep` sleep is now available, run:

```bash
cat /sys/power/mem_sleep
```

_Expected output if successful:_ `s2idle [deep]`

---

## Verification

To verify that the kernel parameter was successfully applied after rebooting, run:

```bash
cat /sys/module/nvme_core/parameters/default_ps_max_latency_us
```

_Expected output:_ `0`

## Undo

Remove the kernel argument from every kernel (and from `/etc/default/grub`), then reboot:

```bash
sudo grubby --update-kernel=ALL --remove-args="nvme_core.default_ps_max_latency_us"
sudo reboot
```

If you changed the BIOS sleep setting in Solution 2, set it back to its original value.

## Related guides

- [nvme-cli Cheat Sheet](nvme-cli-cheat-sheet.md)
- [`smartctl` Comprehensive Cheat Sheet](smartctl-cheat-sheet.md)
- [fwupdmgr Firmware Update Cheat Sheet](../hardware-and-firmware/fwupdmgr-firmware-update-cheat-sheet.md)
