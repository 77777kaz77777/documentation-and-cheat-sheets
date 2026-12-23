# firewalld Cheat Sheet

firewalld zones, services, ports and rules on Fedora, RHEL, Rocky and AlmaLinux.

Fedora and other RHEL-based distributions use **firewalld** as the default dynamic firewall manager. It uses the concept of "Zones" to define trust levels for network connections and interfaces.

**Tested on:** Fedora 44 KDE Plasma

> **Crucial Concept: Runtime vs. Permanent**
>
> - Commands run _without_ `--permanent` apply immediately but are lost on reboot or reload.
> - Commands run _with_ `--permanent` are saved to disk but do not apply immediately. You must run `sudo firewall-cmd --reload` to activate them.

## 1. Service Control & Status

Manage the underlying `firewalld` system service and check overall status.

**Check if the firewalld systemd service is running:**

```bash
sudo systemctl status firewalld
```

**Start firewalld and enable it to launch on boot:**

```bash
sudo systemctl enable --now firewalld
```

**Quick check to see if the firewall is actively running:**

```bash
sudo firewall-cmd --state
```

**Reload permanent rules into runtime (does not drop connections):**

```bash
sudo firewall-cmd --reload
```

**Reload rules and _drop_ all active connections (use if state matching breaks):**

```bash
sudo firewall-cmd --complete-reload
```

## 2. Managing Zones

Zones dictate the default behavior for incoming traffic on the interfaces or sources assigned to them.

**View the current default zone:**

```bash
sudo firewall-cmd --get-default-zone
```

**Set the default zone for all unassigned interfaces:**

```bash
sudo firewall-cmd --set-default-zone=public
```

**List currently active zones and their bound interfaces/sources:**

```bash
sudo firewall-cmd --get-active-zones
```

**List all available zones on the system:**

```bash
sudo firewall-cmd --get-zones
```

**List all settings for the default zone:**

```bash
sudo firewall-cmd --list-all
```

**List all settings for a specific zone (e.g., `home`):**

```bash
sudo firewall-cmd --zone=home --list-all
```

### Interface Management

```bash
# Temporarily assign an interface to a specific zone
sudo firewall-cmd --zone=internal --change-interface=eth0

# Permanently assign an interface to a zone
sudo firewall-cmd --permanent --zone=internal --change-interface=eth0
```

## 3. Services and Ports

Instead of remembering ports, Firewalld allows you to allow/block predefined services (like HTTP, SSH, FTP).

### Managing Services

```bash
# List all predefined services firewalld knows about
sudo firewall-cmd --get-services

# Allow a service temporarily (until next reload/reboot)
sudo firewall-cmd --add-service=http

# Allow a service permanently
sudo firewall-cmd --permanent --add-service=https

# Remove a service permanently
sudo firewall-cmd --permanent --remove-service=ftp
```

### Managing Ports directly

```bash
# Open a specific port permanently (TCP or UDP)
sudo firewall-cmd --permanent --add-port=8080/tcp

# Open a range of ports
sudo firewall-cmd --permanent --add-port=5000-5050/udp

# Remove a port
sudo firewall-cmd --permanent --remove-port=8080/tcp
```

## 4. IP Addressing and Subnets (Sources)

You can trust or untrust specific IP addresses by binding them to specific zones (like `trusted` or `drop`).

```bash
# Allow all traffic from a specific IP (bind it to the 'trusted' zone)
sudo firewall-cmd --permanent --zone=trusted --add-source=192.168.1.50

# Block all traffic from an IP (bind it to the 'drop' zone)
sudo firewall-cmd --permanent --zone=drop --add-source=203.0.113.10

# Allow traffic from an entire subnet to a specific zone
sudo firewall-cmd --permanent --zone=internal --add-source=10.0.0.0/24

# Remove an IP from a zone
sudo firewall-cmd --permanent --zone=drop --remove-source=203.0.113.10
```

## 5. Rich Rules (Advanced Filtering)

Rich rules provide more granular control, allowing you to combine IPs, ports, and actions (allow, drop, reject, rate-limit).

```bash
# Block a specific IP address completely
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="192.168.1.100" drop'

# Allow a specific IP to access only a specific port (e.g., SSH)
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="192.168.1.50" port port="22" protocol="tcp" accept'

# Rate limit SSH connections (e.g., max 3 connections per minute)
sudo firewall-cmd --permanent --add-rich-rule='rule service name="ssh" limit value="3/m" accept'
```

## 6. Port Forwarding and Masquerading (NAT)

Useful if your Fedora machine is acting as a router or hosting containers/VMs.

```bash
# Enable masquerading (NAT) on a zone (required for port forwarding to work)
sudo firewall-cmd --permanent --zone=public --add-masquerade

# Forward incoming traffic on port 80 to port 8080 on the same machine
sudo firewall-cmd --permanent --zone=public --add-forward-port=port=80:proto=tcp:toport=8080

# Forward incoming traffic on port 80 to a different internal IP (192.168.1.10)
sudo firewall-cmd --permanent --zone=public --add-forward-port=port=80:proto=tcp:toport=80:toaddr=192.168.1.10
```

## 7. Panic Mode (Emergency)

If you are under attack or need to immediately sever all network communications, use Panic Mode. _Warning: This will drop SSH connections!_

**Drop all incoming and outgoing packets immediately:**

```bash
sudo firewall-cmd --panic-on
```

**Disable panic mode and restore normal routing:**

```bash
sudo firewall-cmd --panic-off
```

**Check if panic mode is currently active:**

```bash
sudo firewall-cmd --query-panic
```

## Related guides

- [SSH and sshd Hardening Cheat Sheet](ssh-hardening-cheat-sheet.md)
