# LibrePods Setup Guide

Set up LibrePods on Linux to get AirPods features such as noise control modes, adaptive transparency, ear detection and battery status. This guide covers the Bluetooth and media-control settings, and installs the AppImage with a systemd timer that keeps it up to date.

**Tested on:** Fedora 45 KDE, kernel 7.3 (AppImage install and auto-update)

## Before you start

- You need `curl`, `python3` and systemd user services (all present on Fedora by default).
- Keep the AppImage out of `~/Downloads`. Cleanup scripts and tools that sort downloads can move or delete it, which breaks the launcher. This guide installs it to `~/AppImages`.
- Restarting Bluetooth disconnects every Bluetooth device for a few seconds.

## 1. System-Level Bluetooth Configuration

The BlueZ Linux stack disables the experimental D-Bus interfaces required to monitor BLE signals by default. LibrePods requires the `--experimental` (`-E`) flag enabled in the Bluetooth systemd service.

Additionally, to ensure the connection remains stable, the BlueZ controller must operate in dual mode (`ControllerMode = dual`), allowing simultaneous standard audio streams and BLE data streams.

## 2. Install the AppImage with Automatic Updates

LibrePods publishes its Linux builds as GitHub releases tagged `linux-*` (for example `linux-v0.1.0`). Most other releases in the repository are Android APKs, so the updater only looks at `linux-*` tags.

### 2.1 Create the updater script

Save this as `~/.local/bin/librepods-update`. It downloads the newest Linux AppImage to `~/AppImages/librepods.appimage` and does nothing if you already have it:

```bash
#!/usr/bin/env bash
# Auto-updater for the LibrePods Linux AppImage (librepods-org/librepods).
# Picks the newest GitHub release whose tag starts with "linux-" and has an AppImage asset.
set -euo pipefail

REPO="librepods-org/librepods"
DEST="$HOME/AppImages/librepods.appimage"
STATE="$HOME/.local/state/librepods-update"
VERFILE="$STATE/version"
mkdir -p "$(dirname "$DEST")" "$STATE"

json=$(curl -fsSL --retry 3 "https://api.github.com/repos/$REPO/releases?per_page=100")
read -r tag url < <(python3 -c '
import sys, json
for r in json.load(sys.stdin):
    if r.get("draft") or not r["tag_name"].startswith("linux-"):
        continue
    for a in r["assets"]:
        if a["name"].lower().endswith(".appimage") and "x86_64" in a["name"]:
            print(r["tag_name"], a["browser_download_url"]); sys.exit()
' <<<"$json")

[[ -n "${tag:-}" ]] || { echo "No Linux AppImage release found"; exit 1; }
current=$(cat "$VERFILE" 2>/dev/null || true)

if [[ "$tag" == "$current" && -x "$DEST" ]]; then
  echo "LibrePods is up to date ($tag)"; exit 0
fi

echo "Updating LibrePods: ${current:-none} -> $tag"
tmp=$(mktemp "$DEST.XXXXXX")
trap 'rm -f "$tmp"' EXIT
curl -fsSL --retry 3 -o "$tmp" "$url"
head -c 4 "$tmp" | grep -q $'\x7fELF' || { echo "Download is not an ELF AppImage"; exit 1; }
chmod 755 "$tmp"
mv -f "$tmp" "$DEST"     # atomic; a running instance keeps its old inode
trap - EXIT
echo "$tag" > "$VERFILE"

command -v notify-send >/dev/null && notify-send -i "$HOME/.local/share/icons/librepods.png" \
  "LibrePods updated" "Now on $tag. Restart LibrePods to use it." 2>/dev/null || true
```

Make it executable and run it once to install LibrePods:

```bash
chmod +x ~/.local/bin/librepods-update
~/.local/bin/librepods-update
```

The file is replaced in one step, so a running copy of LibrePods keeps working. Restart LibrePods after an update to use the new version.

### 2.2 Add a launcher

Put a 256x256 PNG icon at `~/.local/share/icons/librepods.png` (any LibrePods icon works), then create the desktop entry:

```bash
cat > ~/.local/share/applications/librepods.desktop <<EOF
[Desktop Entry]
Type=Application
Name=LibrePods
Comment=AirPods features on Linux
Icon=$HOME/.local/share/icons/librepods.png
TryExec=$HOME/AppImages/librepods.appimage
Exec=$HOME/AppImages/librepods.appimage
Categories=Utility;
EOF
update-desktop-database ~/.local/share/applications
```

### 2.3 Schedule daily update checks

Create a systemd user service and timer. The timer runs 5 minutes after boot and then once a day. `Persistent=true` catches up on checks missed while the machine was off.

```bash
mkdir -p ~/.config/systemd/user

cat > ~/.config/systemd/user/librepods-update.service <<'EOF'
[Unit]
Description=Update LibrePods AppImage
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=%h/.local/bin/librepods-update
EOF

cat > ~/.config/systemd/user/librepods-update.timer <<'EOF'
[Unit]
Description=Check for LibrePods updates daily

[Timer]
OnBootSec=5min
OnUnitActiveSec=1d
Persistent=true
RandomizedDelaySec=15min

[Install]
WantedBy=timers.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now librepods-update.timer
```

**About Gear Lever:** Gear Lever can also manage AppImages, but its GitHub updater needs a filename pattern that matches the release asset (`librepods-x86_64.AppImage`), and it drops the app if the file moves. If you used Gear Lever for LibrePods before, remove it there so the two don't conflict.

## 3. Enabling Media Controls (PipeWire/WirePlumber)

If tap gestures (Play/Pause/Skip) are not functioning, AVRCP support must be enabled. For systems utilizing PipeWire/WirePlumber:

1. Create a WirePlumber configuration directory and file:

```bash
mkdir -p ~/.config/wireplumber/wireplumber.conf.d/
nano ~/.config/wireplumber/wireplumber.conf.d/51-bluez-avrcp.conf
```

1. Add the following block to enable the dummy AVRCP player:

```ini
monitor.bluez.properties = {
  bluez5.dummy-avrcp-player = true
}
```

1. Restart WirePlumber:

```bash
systemctl --user restart wireplumber
```

## 4. Command-Line Controls

LibrePods includes `librepods-ctl` to control the AirPods directly from the terminal or in scripts while the main application is running.

**Disable noise control:**

```bash
librepods-ctl noise:off
```

**Enable Active Noise Cancellation:**

```bash
librepods-ctl noise:anc
```

**Enable Transparency mode:**

```bash
librepods-ctl noise:transparency
```

**Enable Adaptive mode:**

```bash
librepods-ctl noise:adaptive
```

## 5. Automated Setup Script

The following Bash script automates the BlueZ systemd override and the WirePlumber AVRCP configuration, then runs the updater from section 2. Create `~/.local/bin/librepods-update` (section 2.1) before running it, and set up the launcher and timer (sections 2.2 and 2.3) afterwards.

### setup_librepods.sh

```bash
#!/bin/bash
# setup_librepods.sh
# Automates LibrePods system requirements and media controls, then installs the AppImage.

if [ "$EUID" -eq 0 ]; then
  echo "Error: Please run this script as your standard user."
  echo "It will prompt for sudo automatically when modifying system directories."
  exit 1
fi

echo "Configuring BlueZ experimental features..."
sudo mkdir -p /etc/systemd/system/bluetooth.service.d

# Write the override configuration to append the experimental flag (-E)
echo -e "[Service]\nExecStart=\nExecStart=/usr/libexec/bluetooth/bluetoothd -E" | sudo tee /etc/systemd/system/bluetooth.service.d/override.conf > /dev/null

echo "Applying systemd configuration and restarting the Bluetooth daemon..."
sudo systemctl daemon-reload
sudo systemctl restart bluetooth

echo "Configuring PipeWire/WirePlumber for AirPods media controls (AVRCP)..."
mkdir -p ~/.config/wireplumber/wireplumber.conf.d/
cat << 'EOF' > ~/.config/wireplumber/wireplumber.conf.d/51-bluez-avrcp.conf
monitor.bluez.properties = {
  bluez5.dummy-avrcp-player = true
}
EOF

echo "Restarting WirePlumber..."
systemctl --user restart wireplumber

echo "Installing the LibrePods AppImage..."
if [ -x ~/.local/bin/librepods-update ]; then
  ~/.local/bin/librepods-update
else
  echo "~/.local/bin/librepods-update not found. Create it from section 2.1 first."
  exit 1
fi

echo "Setup complete!"
```

## Check it worked

```bash
systemctl --user list-timers librepods-update.timer   # shows the next check
librepods-update                                      # "LibrePods is up to date (linux-v...)"
journalctl --user -u librepods-update -n 20           # log of past checks
```

## Quick reference

| Task | Command |
| --- | --- |
| Check for an update now | `librepods-update` |
| See when the next check runs | `systemctl --user list-timers librepods-update.timer` |
| Read the update log | `journalctl --user -u librepods-update` |
| Pause automatic updates | `systemctl --user disable --now librepods-update.timer` |
| Installed version | `cat ~/.local/state/librepods-update/version` |

## If it goes wrong / undo

Remove the auto-updater and AppImage:

```bash
systemctl --user disable --now librepods-update.timer
rm ~/.config/systemd/user/librepods-update.{service,timer}
systemctl --user daemon-reload
rm ~/.local/bin/librepods-update ~/AppImages/librepods.appimage
rm -r ~/.local/state/librepods-update
rm ~/.local/share/applications/librepods.desktop ~/.local/share/icons/librepods.png
```

Revert the Bluetooth and WirePlumber changes:

```bash
sudo rm /etc/systemd/system/bluetooth.service.d/override.conf
sudo systemctl daemon-reload && sudo systemctl restart bluetooth
rm ~/.config/wireplumber/wireplumber.conf.d/51-bluez-avrcp.conf
systemctl --user restart wireplumber
```

## Related guides

- [AirPods Pro microphone configuration](airpods-pro-microphone-guide.md)
- [AppImage installation guide](../package-management/appimage-installation-guide.md)

## Sources

- [LibrePods Official Repository](https://github.com/librepods-org/librepods)
