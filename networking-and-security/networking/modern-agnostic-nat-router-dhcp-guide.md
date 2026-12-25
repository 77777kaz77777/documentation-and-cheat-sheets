# NAT Router and DHCP Server on Any Distro

Turn any Linux machine, VM or container into a NAT router with DHCP and DNS.

This guide and automation script turns any Linux system (Virtual Machine, LXC/LXD Container, or Bare-Metal Server) into a lightweight, high-performance **NAT Router, DHCP Server, and Caching DNS Forwarder**.

🔗 **Script Repository:** [setup-router.sh on GitHub](https://github.com/77777kaz77777/sysadmin-automation-scripts/blob/main/networking/setup-router.sh)

---

## Why This Script Was Modernized

Legacy Linux routing scripts typically rely on outdated tools (`iptables`, `isc-dhcp-server`, and `apt-get`) that are either deprecated or locked to Debian-based distributions. Here is how this script upgrades the stack:

1. **Distro-Agnostic Package Management:** Automatically detects and supports `apt` (Debian/Ubuntu), `dnf` (RHEL/Fedora/Alma/Rocky), `pacman` (Arch), and `zypper` (openSUSE).
2. **`nftables` instead of `iptables`:** Replaces legacy `iptables` and `iptables-persistent` with a clean, atomic `nftables` ruleset (`/etc/router/router.nft`, loaded at boot by its own service) for faster packet filtering and NAT masquerading.
3. **`dnsmasq` instead of `isc-dhcp-server`:** Uses `dnsmasq` to provide both DHCP and local caching DNS. Note that ISC has officially ended maintenance for `isc-dhcp-server`.
4. **Systemd-Resolved Deconfliction:** `dnsmasq` listens only on the LAN address, so `systemd-resolved` (common on Ubuntu and Fedora) keeps port 53 on `127.0.0.53` and the router keeps its own DNS.
5. **Strict Error Handling:** Uses `set -euo pipefail` and avoids dangerous variable exports in favor of scoped evaluation.

---

## Network Architecture

```text
                        +---------------------------------------+
                        |          LINUX NAT ROUTER             |
                        |         (VM or LXC Container)         |
+--------------+        |                                       |        +-------------------+
|              |  WAN   |  +---------------------------------+  |  LAN   |   LAN Switch /    |
| The Internet |=======>|  | IPv4 Forwarding + nftables NAT  |  |=======>|  Internal Bridge  |
|              | (eth0) |  +---------------------------------+  | (eth1) |  (192.168.1.0/24) |
+--------------+        |  |     dnsmasq (DHCP + DNS)        |  |        +-------------------+
                        |  +---------------------------------+  |          |       |       |
                        +---------------------------------------+          v       v       v
                                                                         [Client VMs / Devices]
                                                                       DHCP: 192.168.1.10 - .100
                                                                       Gateway/DNS: 192.168.1.1
```

* **WAN Interface (e.g., `eth0`):** Connects to your upstream network or the Internet. Outbound traffic from the LAN is masqueraded behind this interface's IP address.
* **LAN Interface (e.g., `eth1`):** Configured with a static gateway IP (`192.168.1.1/24` by default). `dnsmasq` listens exclusively on this interface to hand out IP leases and resolve DNS queries for downstream clients.

---

## Environment Setup Guide

### Option 1: Virtual Machine Setup (Proxmox / KVM / VirtualBox / VMware)

A Virtual Machine provides complete kernel isolation and is the most straightforward way to deploy a dedicated router.

1. **Create the VM:**
   * **CPU:** 1–2 vCPUs
   * **RAM:** 512 MB – 1 GB
   * **Storage:** 8–10 GB
   * **OS:** Any modern Linux distro (Debian 12, Ubuntu 24.04, Rocky Linux 9, Arch, etc.)
2. **Configure Network Interfaces:**
   * **Network Adapter 1 (WAN / `eth0`):** Attach to your hypervisor's main **Bridged** or **NAT** network that has Internet access.
   * **Network Adapter 2 (LAN / `eth1`):** Attach to an **Isolated Internal Network** or a dedicated **Linux Bridge / VLAN** (e.g., `vmbr1` in Proxmox) with **no hypervisor DHCP enabled**.
3. **Attach Client VMs:**
   * Connect your downstream test VMs to that same isolated LAN bridge (`vmbr1` / Internal Network) so they request DHCP leases from your new router VM.

---

### Option 2: Container Setup (LXD / Incus / Proxmox LXC)

> **⚠️ Note on Docker:** Running a full NAT router and DHCP server inside a standard Docker container is an anti-pattern because Docker manages its own `iptables`/`nftables` chains and network namespaces. **LXC/LXD system containers** are strongly recommended instead.

1. **Create an Isolated LAN Bridge on the Host:**

   ```bash
   lxc network create lan0 ipv4.address=none ipv6.address=none
   ```

2. **Launch the Router Container:**

   ```bash
   lxc launch images:debian/12 router-ct
   ```

3. **Attach WAN and LAN Interfaces:**

   ```bash
   # Attach WAN interface (connected to default internet-facing lxdbr0)
   lxc config device add router-ct eth0 nic nictype=bridged parent=lxdbr0 name=eth0

   # Attach LAN interface (connected to isolated lan0 bridge)
   lxc config device add router-ct eth1 nic nictype=bridged parent=lan0 name=eth1
   ```

4. **Grant Networking Capabilities:**
   To manipulate `nftables` and bind raw sockets for DHCP, ensure the container has sufficient permissions:

   ```bash
   lxc config set router-ct security.privileged true
   lxc restart router-ct
   ```

---

## Quick Start & Installation

You can download and run the script directly from the [GitHub Repository](https://github.com/77777kaz77777/sysadmin-automation-scripts/blob/main/networking/setup-router.sh):

```bash
# Download the script from GitHub
curl -fsSL https://raw.githubusercontent.com/77777kaz77777/sysadmin-automation-scripts/main/networking/setup-router.sh -o setup-router.sh

# Make it executable
chmod +x setup-router.sh

# Run as root
sudo ./setup-router.sh
```

---

## What the Script Changes

The [full script](https://github.com/77777kaz77777/sysadmin-automation-scripts/blob/main/networking/setup-router.sh) is on GitHub. It asks for the interfaces and addresses, checks them, then writes:

| File or setting | Purpose |
| :--- | :--- |
| `/etc/sysctl.d/99-router-forward.conf` | Turns on IPv4 forwarding |
| `/etc/router/router.nft` | Firewall and NAT rules, in their own tables |
| `/etc/systemd/system/router-firewall.service` | Loads those rules at every boot |
| `/etc/dnsmasq.conf` | DHCP and DNS (the original is kept as `/etc/dnsmasq.conf.orig`) |
| `router-lan` connection, or the systemd-networkd/ifupdown equivalent | LAN address that survives reboots |

* Preview everything first with `sudo ./setup-router.sh --dry-run`.
* New connections from the WAN side are blocked, **including SSH**. If you manage the machine over its WAN interface, run `sudo ALLOW_WAN_SSH=yes ./setup-router.sh` instead, or you will be locked out.
* If `firewalld` or `ufw` is running, the script asks to turn it off, because it would override these rules.

---

## Verification & Troubleshooting

Once you have run the script, you can verify everything is working using these commands:

* **Check Active `nftables` Rules:**

  ```bash
  sudo nft list ruleset
  ```

* **Check `dnsmasq` Service & Logs:**

  ```bash
  sudo systemctl status dnsmasq
  sudo journalctl -u dnsmasq -f
  ```

* **View Active DHCP Leases:**

  ```bash
  cat /var/lib/misc/dnsmasq.leases
  ```

* **Check It After a Reboot:**

  ```bash
  systemctl is-active router-firewall dnsmasq
  ip -br addr
  ```

## Undo

These steps are for systems with NetworkManager, such as Fedora and Rocky:

```bash
# Stop DHCP/DNS and restore the original dnsmasq config
sudo systemctl disable --now dnsmasq
[ -f /etc/dnsmasq.conf.orig ] && sudo mv /etc/dnsmasq.conf.orig /etc/dnsmasq.conf

# Remove the firewall and NAT rules
sudo systemctl disable --now router-firewall
sudo rm -r /etc/systemd/system/router-firewall.service /etc/router
sudo systemctl daemon-reload

# Turn off routing
sudo rm /etc/sysctl.d/99-router-forward.conf
sudo sysctl -w net.ipv4.ip_forward=0

# Remove the LAN address
sudo nmcli con delete router-lan
```

On Debian or Ubuntu without NetworkManager, replace the last command by deleting `/etc/systemd/network/10-router-lan.network` or `/etc/network/interfaces.d/router-lan`, then reboot.

If the script turned off `firewalld`, start it again with `sudo systemctl enable --now firewalld`.

## Related guides

* [nftables Cheat Sheet](../security/nftables-cheat-sheet.md)
* [OpenWrt UCI (Unified Configuration Interface) Cheat Sheet](openwrt-uci-command-cheat-sheet.md)
* [Linux Comprehensive Networking Tools Guide](linux-comprehensive-networking-guide.md)
