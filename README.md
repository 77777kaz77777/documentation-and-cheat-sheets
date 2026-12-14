# Documentation and Cheat Sheets

[![Deploy site](https://github.com/77777kaz77777/documentation-and-cheat-sheets/actions/workflows/deploy-mkdocs.yml/badge.svg)](https://github.com/77777kaz77777/documentation-and-cheat-sheets/actions/workflows/deploy-mkdocs.yml)
[![Link check](https://github.com/77777kaz77777/documentation-and-cheat-sheets/actions/workflows/markdown-link-checker.yml/badge.svg)](https://github.com/77777kaz77777/documentation-and-cheat-sheets/actions/workflows/markdown-link-checker.yml)
[![License: MIT](https://img.shields.io/github/license/77777kaz77777/documentation-and-cheat-sheets)](LICENSE)

Cheat sheets, runbooks, and command-line references for Linux system administration, containers, virtualization, networking, and Windows and macOS.

**📖 Read it as a website: [77777kaz77777.github.io/documentation-and-cheat-sheets](https://77777kaz77777.github.io/documentation-and-cheat-sheets/)** (search, dark mode, and copy buttons on every command).

## How It's Organised

| Folder | What's in it |
| --- | --- |
| [`fedora/`](fedora/) | Fedora setup, tuning, and fixes (tested on Fedora 44 KDE Plasma) |
| [`linux-general/`](linux-general/) | Commands, system administration, packages, storage, hardware, and desktops for any distro |
| [`networking-and-security/`](networking-and-security/) | Networking, VPNs, DNS, firewalls, SSH, and auditing |
| [`containers/`](containers/) | Podman, Quadlets, Docker, and LXC |
| [`virtualization/`](virtualization/) | Proxmox, KVM/virt-manager, and VM recovery runbooks |
| [`automation-and-git/`](automation-and-git/) | Ansible, Git, and GitHub setup |
| [`windows-and-macos/`](windows-and-macos/) | Windows (CMD, PowerShell, WinGet) and macOS references |

The full list of guides is below. New guides follow the [guide template](.github/GUIDE_TEMPLATE.md).

---

## 🌳 Repository Structure

<!-- START_SECTION:tree -->
### 📁 automation-and-git (Ansible & Git Guides)

| File | Description |
| --- | --- |
| <a href="automation-and-git/ansible-automation-cheat-sheet.md"><code>ansible-automation-cheat-sheet.md</code></a> | Ansible Cheat Sheet |
| <a href="automation-and-git/git-command-line-guide.md"><code>git-command-line-guide.md</code></a> | Git Command-Line Reference Guide |
| <a href="automation-and-git/git-dotfiles-maintenance-cheat-sheet.md"><code>git-dotfiles-maintenance-cheat-sheet.md</code></a> | Back Up Dotfiles with Git |
| <a href="automation-and-git/github-terminal-setup-guide.md"><code>github-terminal-setup-guide.md</code></a> | GitHub Terminal Setup Guide |
| <a href="automation-and-git/obsidian-github-sync-guide.md"><code>obsidian-github-sync-guide.md</code></a> | Obsidian + GitHub Sync Guide (Flatpak, Deploy Keys) |

### 📁 containers (Docker, Podman, and LXC Guides)

| File | Description |
| --- | --- |
| <a href="containers/docker-cli-compose-cheat-sheet.md"><code>docker-cli-compose-cheat-sheet.md</code></a> | Docker and Docker Compose Command-Line Reference Guide |
| <a href="containers/lxc-cheat-sheet.md"><code>lxc-cheat-sheet.md</code></a> | LXC and LXD Cheat Sheet |
| <a href="containers/podman-cheat-sheet.md"><code>podman-cheat-sheet.md</code></a> | Essential commands for running daemonless containers with Podman |
| <a href="containers/podman-desktop-guide.md"><code>podman-desktop-guide.md</code></a> | How to install and set up the Podman Desktop GUI |
| <a href="containers/podman-quadlets-cheat-sheet.md"><code>podman-quadlets-cheat-sheet.md</code></a> | Podman Quadlets Cheat Sheet |

### 📁 fedora (Fedora Linux Specific Documentation (tested on Fedora 44 KDE Plasma))

| File | Description |
| --- | --- |
| <a href="fedora/asus-rog-fedora-setup.md"><code>asus-rog-fedora-setup.md</code></a> | ASUS ROG Zephyrus G15 Setup Guide for Fedora KDE |
| <a href="fedora/dnf-command-reference.md"><code>dnf-command-reference.md</code></a> | DNF Command Reference |
| <a href="fedora/dnf-optimization-and-configuration-guide.md"><code>dnf-optimization-and-configuration-guide.md</code></a> | DNF Package Manager Speed Optimization & Configuration Guide |
| <a href="fedora/fedora-alacritty-setup-and-verification.md"><code>fedora-alacritty-setup-and-verification.md</code></a> | Set Up Alacritty on Fedora |
| <a href="fedora/fedora-dnf5-tailscale-repository-fix.md"><code>fedora-dnf5-tailscale-repository-fix.md</code></a> | Fixes and syntax for setting up Tailscale repositories with DNF5 on Fedora |
| <a href="fedora/fedora-kde-grub-btrfs-advanced.md"><code>fedora-kde-grub-btrfs-advanced.md</code></a> | Btrfs Snapshots in the GRUB Menu (grub-btrfs) on Fedora KDE |
| <a href="fedora/fedora-kde-ssd-formatting-btrbk.md"><code>fedora-kde-ssd-formatting-btrbk.md</code></a> | Format a Second SSD and Automate Btrbk Snapshots |
| <a href="fedora/fedora-kernel-compilation-guide.md"><code>fedora-kernel-compilation-guide.md</code></a> | Compile and Install a Custom Kernel on Fedora |
| <a href="fedora/fedora-linux-btrfs-recovery.md"><code>fedora-linux-btrfs-recovery.md</code></a> | CLI methods for rescuing a corrupted Btrfs filesystem on Fedora |
| <a href="fedora/fedora-nvidia-installation-guide.md"><code>fedora-nvidia-installation-guide.md</code></a> | Install NVIDIA Drivers on Fedora (RPM Fusion) |
| <a href="fedora/fedora-quick-reference.md"><code>fedora-quick-reference.md</code></a> | Fedora Quick Reference |
| <a href="fedora/fedora-tpm2-luks-autounlock-guide.md"><code>fedora-tpm2-luks-autounlock-guide.md</code></a> | Unlock LUKS Automatically with TPM 2.0 on Fedora |
| <a href="fedora/fix-mux-plymouth-deadlock.md"><code>fix-mux-plymouth-deadlock.md</code></a> | How to fix boot deadlocks caused by MUX switches and Plymouth |
| <a href="fedora/kdeconnect-fedora-ios-troubleshooting.md"><code>kdeconnect-fedora-ios-troubleshooting.md</code></a> | Troubleshooting KDE Connect: Fedora KDE to iOS |
| <a href="fedora/troubleshooting-dracut-nvidia-module-error.md"><code>troubleshooting-dracut-nvidia-module-error.md</code></a> | Troubleshooting: dracut-install Failed to find module 'nvidia' |

### 📁 linux-general/commands-and-shell (Core Commands, Bash & Shell)

| File | Description |
| --- | --- |
| <a href="linux-general/commands-and-shell/bash-configuration-guide.md"><code>bash-configuration-guide.md</code></a> | Bash Configuration and Environment Automation Guide |
| <a href="linux-general/commands-and-shell/linux-commands-cheat-sheet-tables.md"><code>linux-commands-cheat-sheet-tables.md</code></a> | Essential Linux Commands Cheat Sheet |
| <a href="linux-general/commands-and-shell/linux-commands-editors-terminals-and-dev-tools.md"><code>linux-commands-editors-terminals-and-dev-tools.md</code></a> | Linux Commands: Editors, Terminals and Dev Tools |
| <a href="linux-general/commands-and-shell/linux-commands-files-and-directories.md"><code>linux-commands-files-and-directories.md</code></a> | Linux Commands: Files and Directories |
| <a href="linux-general/commands-and-shell/linux-commands-networking.md"><code>linux-commands-networking.md</code></a> | Linux Commands: Networking |
| <a href="linux-general/commands-and-shell/linux-commands-shell-and-text-processing.md"><code>linux-commands-shell-and-text-processing.md</code></a> | Linux Commands: Shell and Text Processing |
| <a href="linux-general/commands-and-shell/linux-commands-users-processes-and-system.md"><code>linux-commands-users-processes-and-system.md</code></a> | Linux Commands: Users, Processes and System |
| <a href="linux-general/commands-and-shell/linux-export-command-guide.md"><code>linux-export-command-guide.md</code></a> | Environment Variables with export |
| <a href="linux-general/commands-and-shell/linux-permissions-reference-expanded.md"><code>linux-permissions-reference-expanded.md</code></a> | A deep dive into managing Linux file permissions, ownership, and ACLs |
| <a href="linux-general/commands-and-shell/make-bash-script-executable.md"><code>make-bash-script-executable.md</code></a> | How to make a Bash script executable and run it from anywhere on the system |
| <a href="linux-general/commands-and-shell/vim-vi-editor-cheat-sheet.md"><code>vim-vi-editor-cheat-sheet.md</code></a> | Core commands for opening, editing, saving, and exiting Vi/Vim |

### 📁 linux-general/desktop-environments (KDE Plasma, Terminals & Desktop Tools)

| File | Description |
| --- | --- |
| <a href="linux-general/desktop-environments/airpods-pro-microphone-guide.md"><code>airpods-pro-microphone-guide.md</code></a> | AirPods Pro 3 Microphone Configuration on Fedora KDE |
| <a href="linux-general/desktop-environments/alacritty-font-rendering-fix.md"><code>alacritty-font-rendering-fix.md</code></a> | Alacritty Rendering Troubleshooting Guide (Fedora KDE) |
| <a href="linux-general/desktop-environments/alacritty-keybindings-cheat-sheet.md"><code>alacritty-keybindings-cheat-sheet.md</code></a> | Alacritty Keybindings Cheat Sheet |
| <a href="linux-general/desktop-environments/arkenfox-configuration-guide.md"><code>arkenfox-configuration-guide.md</code></a> | Arkenfox Configuration and Updater Guide |
| <a href="linux-general/desktop-environments/fastfetch-configuration-guide.md"><code>fastfetch-configuration-guide.md</code></a> | How to tweak and customize system info outputs using Fastfetch |
| <a href="linux-general/desktop-environments/kde-plasma-6-multi-monitor-troubleshooting.md"><code>kde-plasma-6-multi-monitor-troubleshooting.md</code></a> | Fixes for multi-monitor display glitches in KDE Plasma 6 |
| <a href="linux-general/desktop-environments/kde-plasma-wayland-shortcuts-cheat-sheet.md"><code>kde-plasma-wayland-shortcuts-cheat-sheet.md</code></a> | Essential keyboard shortcuts for getting around KDE Plasma on Wayland |
| <a href="linux-general/desktop-environments/librepods-setup-guide.md"><code>librepods-setup-guide.md</code></a> | LibrePods Setup Guide |
| <a href="linux-general/desktop-environments/sublime-text-linux-shortcuts.md"><code>sublime-text-linux-shortcuts.md</code></a> | Must-know keyboard shortcuts for Sublime Text on Linux |
| <a href="linux-general/desktop-environments/ubuntu-dock-show-apps-button.md"><code>ubuntu-dock-show-apps-button.md</code></a> | Move the Ubuntu Dock "Show Applications" Button |

### 📁 linux-general/hardware-and-firmware (Firmware Updates & Hardware Quirks)

| File | Description |
| --- | --- |
| <a href="linux-general/hardware-and-firmware/asusctl-cheat-sheet.md"><code>asusctl-cheat-sheet.md</code></a> | asusctl Cheat Sheet (ASUS ROG) |
| <a href="linux-general/hardware-and-firmware/cardwire-cheat-sheet.md"><code>cardwire-cheat-sheet.md</code></a> | Cardwire Cheat Sheet |
| <a href="linux-general/hardware-and-firmware/disable-amdgpu-grub.md"><code>disable-amdgpu-grub.md</code></a> | Disable the Integrated AMD GPU on Fedora (GRUB Blacklist) |
| <a href="linux-general/hardware-and-firmware/fwupdmgr-firmware-update-cheat-sheet.md"><code>fwupdmgr-firmware-update-cheat-sheet.md</code></a> | fwupdmgr Firmware Update Cheat Sheet |
| <a href="linux-general/hardware-and-firmware/hardware-troubleshooting-cheat-sheet.md"><code>hardware-troubleshooting-cheat-sheet.md</code></a> | Linux Hardware Troubleshooting Cheat Sheet |
| <a href="linux-general/hardware-and-firmware/nvidia-cuda-monitoring-cheat-sheet.md"><code>nvidia-cuda-monitoring-cheat-sheet.md</code></a> | NVIDIA GPU and CUDA Monitoring Cheat Sheet |
| <a href="linux-general/hardware-and-firmware/wifi-hardware-replacement-guide.md"><code>wifi-hardware-replacement-guide.md</code></a> | Comprehensive Post-Wi-Fi Hardware Replacement Diagnostic Guide |

### 📁 linux-general/package-management (Package Managers & App Formats)

| File | Description |
| --- | --- |
| <a href="linux-general/package-management/apk-command-reference.md"><code>apk-command-reference.md</code></a> | apk Command Reference (Alpine Linux) |
| <a href="linux-general/package-management/appimage-installation-guide.md"><code>appimage-installation-guide.md</code></a> | How to Install and Run AppImages on Linux |
| <a href="linux-general/package-management/apt-command-reference.md"><code>apt-command-reference.md</code></a> | Everyday package management commands for Debian and Ubuntu using APT |
| <a href="linux-general/package-management/brew-command-reference.md"><code>brew-command-reference.md</code></a> | Essential Homebrew commands for installing software on macOS and Linux |
| <a href="linux-general/package-management/flatpak-command-reference.md"><code>flatpak-command-reference.md</code></a> | Flatpak Command Reference Guide (Linux Desktop) |
| <a href="linux-general/package-management/guide-to-using-alien.md"><code>guide-to-using-alien.md</code></a> | The Comprehensive Guide to Using `alien` |
| <a href="linux-general/package-management/pacman-command-reference.md"><code>pacman-command-reference.md</code></a> | Pacman Command Reference Guide |
| <a href="linux-general/package-management/zypper-command-reference.md"><code>zypper-command-reference.md</code></a> | Zypper Command Reference Guide (openSUSE / SUSE Linux Enterprise) |

### 📁 linux-general/storage-and-filesystems (BTRFS, ZFS, RAID & Storage Utilities)

| File | Description |
| --- | --- |
| <a href="linux-general/storage-and-filesystems/btrbk-snapshot-automation-cheat-sheet.md"><code>btrbk-snapshot-automation-cheat-sheet.md</code></a> | Steps to automate Btrfs snapshots and backups using Btrbk |
| <a href="linux-general/storage-and-filesystems/btrfs-cheat-sheet.md"><code>btrfs-cheat-sheet.md</code></a> | Btrfs Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/lvm-cheat-sheet.md"><code>lvm-cheat-sheet.md</code></a> | LVM Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/ncdu-command-reference.md"><code>ncdu-command-reference.md</code></a> | How to hunt down large files and analyze disk usage using NCDU |
| <a href="linux-general/storage-and-filesystems/nvme-cli-cheat-sheet.md"><code>nvme-cli-cheat-sheet.md</code></a> | nvme-cli Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/nvme-troubleshooting-guide.md"><code>nvme-troubleshooting-guide.md</code></a> | NVMe Unsafe Shutdown Troubleshooting Guide |
| <a href="linux-general/storage-and-filesystems/raid-cheat-sheet.md"><code>raid-cheat-sheet.md</code></a> | RAID Cheatsheet for Beginners |
| <a href="linux-general/storage-and-filesystems/restic-backrest-backup-cheat-sheet.md"><code>restic-backrest-backup-cheat-sheet.md</code></a> | restic and Backrest Backup Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/samba-mount-guide.md"><code>samba-mount-guide.md</code></a> | Mount SMB/CIFS Network Shares |
| <a href="linux-general/storage-and-filesystems/smartctl-cheat-sheet.md"><code>smartctl-cheat-sheet.md</code></a> | `smartctl` Comprehensive Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/snapper-snapshot-management-cheat-sheet.md"><code>snapper-snapshot-management-cheat-sheet.md</code></a> | Commands to create filesystem snapshots and roll back changes using Snapper |
| <a href="linux-general/storage-and-filesystems/storage-management-reference.md"><code>storage-management-reference.md</code></a> | Storage Management Command Reference Guide |
| <a href="linux-general/storage-and-filesystems/xfs-cheat-sheet.md"><code>xfs-cheat-sheet.md</code></a> | XFS Cheat Sheet |
| <a href="linux-general/storage-and-filesystems/zfs-administration-cheat-sheet.md"><code>zfs-administration-cheat-sheet.md</code></a> | ZFS Administration Cheat Sheet |

### 📁 linux-general/system-administration (systemd, Boot & System Tools)

| File | Description |
| --- | --- |
| <a href="linux-general/system-administration/cockpit-cheat-sheet.md"><code>cockpit-cheat-sheet.md</code></a> | Cockpit Cheat Sheet |
| <a href="linux-general/system-administration/enterprise-linux-ecosystem-and-commands-2026.md"><code>enterprise-linux-ecosystem-and-commands-2026.md</code></a> | A breakdown of the 2026 Enterprise Linux landscape plus core admin commands |
| <a href="linux-general/system-administration/grubby-command-reference.md"><code>grubby-command-reference.md</code></a> | grubby Command Reference |
| <a href="linux-general/system-administration/linux-source-installation-guide.md"><code>linux-source-installation-guide.md</code></a> | Steps to compile and install Linux software directly from source code |
| <a href="linux-general/system-administration/linux-time-sync-fix-guide.md"><code>linux-time-sync-fix-guide.md</code></a> | Fix Wrong Time on Debian, Rocky Linux and Proxmox VE |
| <a href="linux-general/system-administration/linux-upstream-midstream-downstream-explained.md"><code>linux-upstream-midstream-downstream-explained.md</code></a> | Upstream, Midstream and Downstream Explained |
| <a href="linux-general/system-administration/linux-ventoy-usb-creation-guide.md"><code>linux-ventoy-usb-creation-guide.md</code></a> | How to format and create a multi-boot Ventoy USB drive on Linux |
| <a href="linux-general/system-administration/ntfy-notifications-cheat-sheet.md"><code>ntfy-notifications-cheat-sheet.md</code></a> | ntfy Notifications Cheat Sheet |
| <a href="linux-general/system-administration/setup-script-documentation.md"><code>setup-script-documentation.md</code></a> | `setup.sh` - Workstation Setup Script Documentation |
| <a href="linux-general/system-administration/systemd-journalctl-cheat-sheet.md"><code>systemd-journalctl-cheat-sheet.md</code></a> | systemd and journalctl Cheat Sheet |
| <a href="linux-general/system-administration/systemd-timers-cheat-sheet.md"><code>systemd-timers-cheat-sheet.md</code></a> | systemd Timers Cheat Sheet |

### 📁 networking-and-security/networking (Network Configuration, DNS & VPN)

| File | Description |
| --- | --- |
| <a href="networking-and-security/networking/adguard-home-management-cheat-sheet.md"><code>adguard-home-management-cheat-sheet.md</code></a> | AdGuard Home Management & DNS Filtering Cheat Sheet |
| <a href="networking-and-security/networking/caddy-reverse-proxy-cheat-sheet.md"><code>caddy-reverse-proxy-cheat-sheet.md</code></a> | Caddy Reverse Proxy Cheat Sheet |
| <a href="networking-and-security/networking/coredns-cheat-sheet.md"><code>coredns-cheat-sheet.md</code></a> | CoreDNS Cheat Sheet |
| <a href="networking-and-security/networking/iproute2-reference-guide.md"><code>iproute2-reference-guide.md</code></a> | iproute2 (ip, ss) Quick Reference |
| <a href="networking-and-security/networking/linux-comprehensive-networking-guide.md"><code>linux-comprehensive-networking-guide.md</code></a> | Linux Comprehensive Networking Tools Guide |
| <a href="networking-and-security/networking/linux-static-ip-configuration.md"><code>linux-static-ip-configuration.md</code></a> | Linux Static IP Configuration Guide |
| <a href="networking-and-security/networking/modern-agnostic-nat-router-dhcp-guide.md"><code>modern-agnostic-nat-router-dhcp-guide.md</code></a> | Modern Distro-Agnostic NAT Router & DHCP Server |
| <a href="networking-and-security/networking/networking-cheat-sheet.md"><code>networking-cheat-sheet.md</code></a> | Networking Concepts and Explanations Cheatsheet |
| <a href="networking-and-security/networking/nmcli-cheat-sheet.md"><code>nmcli-cheat-sheet.md</code></a> | nmcli Cheat Sheet |
| <a href="networking-and-security/networking/openwrt-uci-command-cheat-sheet.md"><code>openwrt-uci-command-cheat-sheet.md</code></a> | OpenWrt UCI (Unified Configuration Interface) Cheat Sheet |
| <a href="networking-and-security/networking/opkg-cheat-sheet.md"><code>opkg-cheat-sheet.md</code></a> | opkg Cheat Sheet (OpenWrt) |
| <a href="networking-and-security/networking/ss-command-options-cheat-sheet.md"><code>ss-command-options-cheat-sheet.md</code></a> | How to inspect network sockets and connections using the ss command |
| <a href="networking-and-security/networking/tailscale-mesh-cli-cheat-sheet.md"><code>tailscale-mesh-cli-cheat-sheet.md</code></a> | Tailscale Mesh Networking Cheat Sheet |
| <a href="networking-and-security/networking/wireguard-cheat-sheet.md"><code>wireguard-cheat-sheet.md</code></a> | WireGuard Cheat Sheet |

### 📁 networking-and-security/security (Firewalls, SELinux & Security Tools)

| File | Description |
| --- | --- |
| <a href="networking-and-security/security/clamav-selinux-implementation-guide.md"><code>clamav-selinux-implementation-guide.md</code></a> | Fedora ClamAV & SELinux Implementation Guide |
| <a href="networking-and-security/security/fedora-firewall-cheat-sheet.md"><code>fedora-firewall-cheat-sheet.md</code></a> | Firewalld Cheat Sheet (Fedora / RHEL / Rocky / AlmaLinux) |
| <a href="networking-and-security/security/fedora-selinux-management-cheat-sheet.md"><code>fedora-selinux-management-cheat-sheet.md</code></a> | Fedora SELinux Management & Context Resolution Cheat Sheet |
| <a href="networking-and-security/security/iptables-cheat-sheet.md"><code>iptables-cheat-sheet.md</code></a> | iptables Cheat Sheet |
| <a href="networking-and-security/security/nftables-cheat-sheet.md"><code>nftables-cheat-sheet.md</code></a> | nftables Cheat Sheet |
| <a href="networking-and-security/security/pentesting-toolkit-cheat-sheet.md"><code>pentesting-toolkit-cheat-sheet.md</code></a> | Penetration Testing Toolkit Cheat Sheet |
| <a href="networking-and-security/security/security-auditing-cheat-sheet.md"><code>security-auditing-cheat-sheet.md</code></a> | Security Auditing Cheat Sheet |
| <a href="networking-and-security/security/ssh-hardening-cheat-sheet.md"><code>ssh-hardening-cheat-sheet.md</code></a> | SSH and sshd Hardening Cheat Sheet |
| <a href="networking-and-security/security/ufw-cheat-sheet.md"><code>ufw-cheat-sheet.md</code></a> | UFW (Uncomplicated Firewall) Command Reference for Ubuntu/Debian |

### 📁 virtualization (Hypervisor & VM Runbooks)

| File | Description |
| --- | --- |
| <a href="virtualization/hyper-v-powershell-cheat-sheet.md"><code>hyper-v-powershell-cheat-sheet.md</code></a> | Hyper-V PowerShell Management Cheat Sheet |
| <a href="virtualization/proxmox-cheat-sheet.md"><code>proxmox-cheat-sheet.md</code></a> | Proxmox Virtual Machine Commands (qm) Cheat Sheet |
| <a href="virtualization/virt-manager-cheat-sheet.md"><code>virt-manager-cheat-sheet.md</code></a> | Virt-Manager & Virsh Command Line Cheat Sheet |
| <a href="virtualization/virt-manager-docker-conflict.md"><code>virt-manager-docker-conflict.md</code></a> | Virt-Manager and Docker: Networking Conflicts Explained |
| <a href="virtualization/virtualization-virt-manager-troubleshooting-fedora.md"><code>virtualization-virt-manager-troubleshooting-fedora.md</code></a> | Virt-Manager Troubleshooting: "No active connection" (Fedora Focus) |
| <a href="virtualization/vmware-btrfs-recovery-guide.md"><code>vmware-btrfs-recovery-guide.md</code></a> | VMware VM Recovery Guide (Btrfs Snapshots) |

### 📁 windows-and-macos/macos (macOS Command-Line References)

| File | Description |
| --- | --- |
| <a href="windows-and-macos/macos/macos-command-line-reference.md"><code>macos-command-line-reference.md</code></a> | macOS Command-Line Reference (Apple Silicon) |
| <a href="windows-and-macos/macos/macos-defaults-and-cli-tips-cheat-sheet.md"><code>macos-defaults-and-cli-tips-cheat-sheet.md</code></a> | macOS defaults, Finder and CLI Tips Cheat Sheet |
| <a href="windows-and-macos/macos/macos-homebrew-cheat-sheet.md"><code>macos-homebrew-cheat-sheet.md</code></a> | macOS Homebrew Cheat Sheet |
| <a href="windows-and-macos/macos/macos-launchd-and-logs-cheat-sheet.md"><code>macos-launchd-and-logs-cheat-sheet.md</code></a> | macOS launchd, Processes and Logs Cheat Sheet |
| <a href="windows-and-macos/macos/macos-networking-cheat-sheet.md"><code>macos-networking-cheat-sheet.md</code></a> | macOS Networking Cheat Sheet |
| <a href="windows-and-macos/macos/macos-security-cheat-sheet.md"><code>macos-security-cheat-sheet.md</code></a> | macOS Security Cheat Sheet |
| <a href="windows-and-macos/macos/macos-system-updates-and-hardware-cheat-sheet.md"><code>macos-system-updates-and-hardware-cheat-sheet.md</code></a> | macOS System, Updates and Hardware Cheat Sheet |

### 📁 windows-and-macos/windows (Windows CMD, PowerShell & Tools)

| File | Description |
| --- | --- |
| <a href="windows-and-macos/windows/windows-cmd-cheat-sheet.md"><code>windows-cmd-cheat-sheet.md</code></a> | Windows CMD and PowerShell Cheat Sheet |
| <a href="windows-and-macos/windows/windows-powershell-active-directory.md"><code>windows-powershell-active-directory.md</code></a> | PowerShell and Active Directory Reference |
| <a href="windows-and-macos/windows/windows-sysinternals-cheat-sheet.md"><code>windows-sysinternals-cheat-sheet.md</code></a> | Sysinternals Cheat Sheet |
| <a href="windows-and-macos/windows/winget-cheat-sheet.md"><code>winget-cheat-sheet.md</code></a> | WinGet Cheat Sheet |
<!-- END_SECTION:tree -->
