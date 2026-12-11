# DNF Package Manager Speed Optimization & Configuration Guide

Speed up DNF on Fedora by raising parallel downloads and enabling fastest-mirror selection in `/etc/dnf/dnf.conf`.

**Tested on:** Fedora 44 KDE Plasma

## 1. Open the DNF configuration file

Open the file using a terminal text editor with elevated privileges:

```bash
sudo nano /etc/dnf/dnf.conf
```

## 2. Update Configuration Parameters

Add or update the parameters under the `[main]` section. If the parameters already exist, change their values; otherwise, append them to the file.

```ini
[main]
gpgcheck=1
installonly_limit=3
clean_requirements_on_remove=true
best=False
skip_if_unavailable=True
max_parallel_downloads=10
fastestmirror=True
```

## 3. Apply Changes

Clear and refresh the metadata cache to apply the changes:

```bash
sudo dnf clean all
sudo dnf makecache
```

## Configuration Parameters Explained

- **`gpgcheck=1`**: Enforces cryptographic signature verification for downloaded packages against trusted local keys before installation.
- **`installonly_limit=3`**: Limits the maximum number of simultaneous versions of "install-only" packages (such as the Linux kernel) that can be kept on the system.
- **`clean_requirements_on_remove=true`**: Automatically purges orphaned dependencies when the parent package is uninstalled.
- **`best=False`**: Instructs DNF to tolerate slightly older or non-ideal package versions during transactions if the absolute latest version cannot be installed due to dependency conflicts.
- **`skip_if_unavailable=True`**: Tells DNF to bypass specific repositories if they are unreachable, offline, or experiencing timeout errors.
- **`max_parallel_downloads=10`**: Increases the maximum number of simultaneous package downloads from 3 up to 10.
- **`fastestmirror=True`**: Measures response times across available mirror servers and automatically selects the fastest responding mirrors.

## Undo

Delete the two lines you added (`max_parallel_downloads=10` and `fastestmirror=True`) from `/etc/dnf/dnf.conf`, then rebuild the cache:

```bash
sudo sed -i '/^max_parallel_downloads=/d; /^fastestmirror=/d' /etc/dnf/dnf.conf
sudo dnf clean all && sudo dnf makecache
```

The other lines in the example are Fedora's defaults, so leave them.

## Related guides

- [DNF Command Reference](dnf-command-reference.md)
- [Fixes and syntax for setting up Tailscale repositories with DNF5 on Fedora](fedora-dnf5-tailscale-repository-fix.md)
- [Fedora Quick Reference](fedora-quick-reference.md)
