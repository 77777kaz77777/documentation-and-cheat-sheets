# grubby Command Reference

Provides a quick-reference guide for using the grubby utility to view, switch, and modify Linux kernel boot parameters and default entries directly from the command line.

## Viewing Kernel Information

**`Display the current default kernel path` — sudo grubby --default-kernel:**

```bash
sudo grubby --default-kernel
```

**`View detailed boot config for a specific kernel` — sudo grubby --info=/path/to/vmlinuz:**

```bash
sudo grubby --info=/boot/vmlinuz-7.2.4-200.fc44.x86_64
```

**`List configuration for all installed kernels` — sudo grubby --info=ALL:**

```bash
sudo grubby --info=ALL
```

## Managing the Default Boot Kernel

**`Set a new default kernel using explicit path` — sudo grubby --set-default=/path/to/vmlinuz:**

```bash
sudo grubby --set-default=/boot/vmlinuz-7.2.4-200.fc44.x86_64
```

**`Set a new default kernel using menu index (0 is first)` — sudo grubby --set-default-index=<index>:**

```bash
sudo grubby --set-default-index=0
```

## Modifying Kernel Boot Arguments

**`Add or modify arguments for a specific kernel` — sudo grubby --update-kernel=/path/to/vmlinuz --args="<args>":**

```bash
sudo grubby --update-kernel=/boot/vmlinuz-7.2.4-200.fc44.x86_64 --args="intel_pstate=disable"
```

**`Add or modify arguments across all kernels` — sudo grubby --update-kernel=ALL --args="<args>":**

```bash
sudo grubby --update-kernel=ALL --args="mitigations=off"
```

**`Remove arguments from a specific kernel` — sudo grubby --update-kernel=/path/to/vmlinuz --remove-args="<args>":**

```bash
sudo grubby --update-kernel=/boot/vmlinuz-7.2.4-200.fc44.x86_64 --remove-args="rhgb quiet"
```

**`Remove arguments across all kernels` — sudo grubby --update-kernel=ALL --remove-args="<args>":**

```bash
sudo grubby --update-kernel=ALL --remove-args="rhgb quiet"
```

**`Add and remove arguments concurrently` — sudo grubby --update-kernel=<target> --args="<args>" --remove-args="<args>":**

```bash
sudo grubby --update-kernel=ALL --args="nomodeset" --remove-args="rhgb quiet"
```

## Related guides

- [Btrfs Snapshots in the GRUB Menu (grub-btrfs) on Fedora KDE](../../fedora/fedora-kde-grub-btrfs-advanced.md)
- [Disable the Integrated AMD GPU on Fedora (GRUB Blacklist)](../hardware-and-firmware/disable-amdgpu-grub.md)
- [Compile and Install a Custom Kernel on Fedora](../../fedora/fedora-kernel-compilation-guide.md)
