# Virt-Manager Troubleshooting: "No active connection" (Fedora Focus)

Fixes and tweaks for running Virt-Manager smoothly on Fedora.

**Tested on:** Fedora 44 KDE Plasma

This guide outlines the steps to resolve the common "No active connection to install on" error in Virtual Machine Manager (Virt-Manager) specifically tailored for Fedora.

> **Disclaimer for Other Distributions:** While the core concepts of starting the virtualization daemon and assigning group permissions remain the same across Linux distributions, specific package managers, group names, or command syntax (such as `usermod` versus `adduser`) can vary. Adjust the commands accordingly if you are using Debian, Ubuntu, or other non-Fedora distributions.

## 1. Start and Enable the Libvirt Service

The background services that run virtual machines might not be running. Since Fedora 35, libvirt uses separate per-driver daemons (`virtqemud` for VMs, `virtnetworkd` for virtual networks, `virtstoraged` for storage pools) instead of the single `libvirtd`. They start on demand through sockets, so enable the sockets:

```bash
sudo systemctl enable --now virtqemud.socket virtnetworkd.socket virtstoraged.socket
systemctl status virtqemud.socket
```

If you installed libvirt on an older release and still use the monolithic daemon, `sudo systemctl enable --now libvirtd` works instead. Don't enable both.

## 2. Check Your User Permissions

If you are logged in as a standard user, you might not have permission to access the socket without root privileges.

Add your user to the `libvirt` group using the Fedora-compatible command:

```bash
sudo usermod -aG libvirt $USER
```

_Note: You will need to log out and log back in (or reboot) for this group change to take effect._

## 3. Manually Connect in Virt-Manager

If the service is running but disconnected in the application:

1. Open Virt-Manager and look at the main window behind this error popup.
2. Check if **QEMU/KVM** is listed and shows as "Not Connected".
3. Right-click on **QEMU/KVM** and select **Connect**.
4. If it isn't listed at all, go to **File > Add Connection**, select **QEMU/KVM** as the hypervisor, and click **Connect**.

## Undo

Remove your user from the `libvirt` group (log out and back in afterwards), and stop the sockets if you no longer want libvirt to start on demand:

```bash
sudo gpasswd -d $USER libvirt
sudo systemctl disable --now virtqemud.socket virtnetworkd.socket virtstoraged.socket
```

## Related guides

- [Virt-Manager & Virsh Command Line Cheat Sheet](virt-manager-cheat-sheet.md)
- [Virt-Manager and Docker: Networking Conflicts Explained](virt-manager-docker-conflict.md)
- [Fedora SELinux Management & Context Resolution Cheat Sheet](../networking-and-security/security/fedora-selinux-management-cheat-sheet.md)
