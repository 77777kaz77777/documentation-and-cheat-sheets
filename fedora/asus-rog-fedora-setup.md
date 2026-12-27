# ASUS ROG Zephyrus G15 Setup on Fedora KDE

Set up an ASUS ROG Zephyrus G15 (Ryzen 9 6900HS, RTX 3070 Ti) on Fedora 44 KDE.

**Tested on:** Fedora 44 KDE Plasma

## Before you start

- Take a snapshot if you use Snapper (`sudo snapper -c root create --description "before asus setup"`): Step 1 removes packages and Step 3 replaces them with `--allowerasing`.
- Step 2 installs the Terra repository with `--nogpgcheck` (only for the bootstrap `terra-release` package, as Terra's own instructions do); packages installed from it afterwards are signature-checked.

## Overview

This configuration replaces legacy repositories with the official Terra repository, provisions `asusctl` for system controls, and deploys `cardwire` for modern hybrid graphics management.

---

## Step 1: Clean Up Legacy Repositories and Packages

Remove deprecated COPR repositories and old software versions to prevent dependency errors.

```bash
sudo dnf copr remove -y lukenukem/asus-linux

sudo dnf remove -y asusctl supergfxctl asusctl-rog-gui
```

## Step 2: Install the Terra Repository

Add the official Terra repository maintained by Fyra Labs to source modern ASUS packages.

```bash
sudo dnf install -y --nogpgcheck \
  --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' \
  terra-release

sudo dnf update -y --refresh
```

## Step 3: Install ASUS Utilities and Cardwire

Install the core management tools while allowing DNF to automatically resolve conflicts with default package managers like `switcheroo-control`.

```bash
sudo dnf install -y --allowerasing asusctl cardwire asusctl-rog-gui
```

## Step 4: Enable System Daemons

Enable the required background services to manage hardware states.

```bash
sudo systemctl enable --now cardwired.service
```

---

## Managing GPU Modes

- **Integrated Mode (Max Battery):**

  ```bash
  cardwire set integrated
  ```

- **Hybrid Mode (Default):**

  ```bash
  cardwire set hybrid
  ```

- **Smart Mode (Dynamic/Optimal Performance):**

  ```bash
  cardwire set smart
  ```

## Verification

To verify that the NVIDIA GPU has successfully powered down to save battery in integrated mode, inspect the power state on the PCI bus:

```bash
cat /sys/bus/pci/devices/0000:01:00.0/power_state
```

_(A return value of `D3cold` indicates the GPU is successfully powered off)._

## Power Profiles and Fan Curves

`asusctl` sets the firmware's power profile (Quiet, Balanced or Performance) through its own service, `asusd`. It doesn't set CPU turbo or frequencies directly.

The desktop's power slider sets the same firmware profile through `tuned-ppd` (Fedora 41 and later) or `power-profiles-daemon`, so the two can override each other. To let the desktop decide, set these to `false` in `/etc/asusd/asusd.ron`, then run `sudo systemctl restart asusd`:

```text
change_platform_profile_on_ac: false,
change_platform_profile_on_battery: false,
platform_profile_linked_epp: false,
```

```bash
asusctl profile set Performance     # or Balanced / Quiet
asusctl fan-curve --get-enabled     # show the active profile's fan curves
```

Set a custom CPU fan curve for the Balanced profile, then switch it on. A new curve is saved as disabled, so the second command is needed every time you change it:

```bash
asusctl fan-curve --mod-profile balanced --fan cpu --data "20c:0%,40c:0%,50c:0%,60c:5%,70c:15%,80c:40%,90c:70%,100c:80%"
asusctl fan-curve --mod-profile balanced --fan cpu --enable-fan-curve true
```

Turn custom curves off again to go back to the firmware curve:

```bash
asusctl fan-curve --mod-profile balanced --enable-fan-curves false
```

## Zephyrus G15 Hardware Notes

- **Kernel:** use kernel 6.19 or newer; it includes the ASUS/ROG platform fixes. Fedora's current kernels are well past this.
- **2022 models:** update the BIOS past version 313. ASUS fixed ACPI on Linux in that release, which stops stuttering in Performance mode.
- **2021 models with a second NVMe drive:** s0ix (s2idle) suspend used to break; this is fixed in kernel 6.1 and later. If suspend still fails, the fallback is a patched DSDT table for S3 sleep, which must be redone after every BIOS update.
- **Laggy external display:** if the USB-C port is wired to the iGPU, use a USB-C to HDMI/DP cable so both screens render on the same GPU.

## Automation script

The [`fedora-rog-setup.sh`](https://github.com/77777kaz77777/linux-environment-automation/blob/main/provisioning/fedora-rog-setup.sh) script in `linux-environment-automation` runs steps 1 to 4.

## Undo

1. Stop and remove cardwire and the ASUS tools:

   ```bash
   sudo systemctl disable --now cardwired.service
   sudo dnf remove -y cardwire asusctl asusctl-rog-gui
   ```

2. Remove the Terra repository and restore the default GPU switcher:

   ```bash
   sudo dnf remove -y terra-release
   sudo dnf install -y switcheroo-control
   ```

3. Or roll back everything with the Snapper snapshot taken in "Before you start".

## Related guides

- [Install NVIDIA Drivers on Fedora (RPM Fusion)](fedora-nvidia-installation-guide.md)
- [Troubleshooting: dracut-install Failed to find module 'nvidia'](troubleshooting-dracut-nvidia-module-error.md)
- [Disable the Integrated AMD GPU on Fedora (GRUB Blacklist)](../linux-general/hardware-and-firmware/disable-amdgpu-grub.md)
- [How to fix boot deadlocks caused by MUX switches and Plymouth](fix-mux-plymouth-deadlock.md)
- [asusctl Cheat Sheet](../linux-general/hardware-and-firmware/asusctl-cheat-sheet.md)
- [Cardwire Cheat Sheet](../linux-general/hardware-and-firmware/cardwire-cheat-sheet.md)
- [NVIDIA GPU and CUDA Monitoring Cheat Sheet](../linux-general/hardware-and-firmware/nvidia-cuda-monitoring-cheat-sheet.md)
