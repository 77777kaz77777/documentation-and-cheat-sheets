# setup.sh Workstation Script

What the `setup.sh` workstation script does and how to run it.

The `setup.sh` script in [linux-environment-automation](https://github.com/77777kaz77777/linux-environment-automation/blob/main/provisioning/setup.sh) bootstraps a Linux workstation: it installs a toolstack, adds software repositories, removes unused apps, installs helper scripts, and sets up the shell and terminal. A menu lets you choose which steps run, or you can choose them with [options](#options). The script is safe to run more than once.

## Target Systems & Requirements

- **Supported Distributions:** Red Hat-based systems (Fedora, RHEL, CentOS Stream, AlmaLinux, Rocky Linux) with `dnf` or `dnf5`, and Arch Linux or CachyOS with `pacman`.
- **Not supported:** Atomic systems such as Silverblue, Kinoite and Fedora COSMIC Atomic. The script stops there, because `dnf` can't change their base system.
- **Privileges:** Run it with `sudo` from your normal user account. It refuses to run as root directly, because shell and desktop settings go to your own home folder.
- **Supported Desktop Environments (DEs):** KDE Plasma, GNOME, COSMIC.

## How It Works

### 1. Initialization and Detection

- **Root Check:** Exits unless it is run with `sudo` from a regular user. A dry run works without `sudo`.
- **Logging:** Writes a timestamped log to `/var/log/workstation-setup-<date>-<time>.log`.
- **System Profiling:** Reads `/etc/os-release` and checks running processes to identify the distribution, version, package manager (`dnf5`, `dnf`, or `pacman`) and the active desktop environment.
- **Menu Setup:** Installs `whiptail` (`newt` or `libnewt`) if it is missing.

### 2. Interactive Selection

A `whiptail` checklist lets you toggle these modules on or off. The desktop step is pre-selected only on KDE Plasma and COSMIC.

#### PREREQS: Prerequisites & Repositories

- Installs base utilities (`curl`, `flatpak`, Go, `git`, `wget`, `unzip`, `fontconfig`).
- On DNF systems, tunes `/etc/dnf/dnf.conf` by setting only the keys it needs (`installonly_limit`, `max_parallel_downloads`, and others). Your other settings are kept, and a dated backup is saved next to the file.
- On DNF systems, adds the Brave and Tailscale repositories, each skipped if already configured.
- On RHEL-based systems, also enables EPEL, CRB and RPM Fusion Free, which some of the core apps need.
- On Arch and CachyOS, updates the whole system first (`pacman -Syu`) and installs `pacman-contrib`.

#### CORE: Core Toolstack

- Installs Brave Origin, Firefox, Zed, Podman, btop, VLC, Nmap, Fastfetch, Tailscale and Alacritty (plus Dolphin on KDE).
- Zed comes from the official repositories on Arch and CachyOS, and from the zed.dev installer elsewhere.
- Skips Brave on Arch and CachyOS, because no AUR packages are used. Skips Alacritty on RHEL-based releases that don't package it.
- Installs everything in one batch, then retries one at a time if the batch fails. Packages not available in your repositories are reported instead of attempted.
- Enables the `tailscaled` service; run `sudo tailscale up` afterwards to log in.

#### DEBLOAT: Desktop Environment Debloat

- Removes common unused apps (such as Thunderbird and LibreOffice) plus a list tailored to the detected desktop (for example KMail on KDE, GNOME Tour on GNOME).
- Only removes packages that are actually installed, then cleans up orphaned dependencies.

#### FLATPAKS: Flatpak Installations

- Adds Flathub and installs LM Studio, Podman Desktop, Zenmap, Trayscale, Eloquent, Switcheroo, Warehouse and Collabora Office.
- If the Trayscale Flatpak fails, builds it with Go instead.

#### GITHUB: Scripts from linux-environment-automation

- Downloads the [linux-environment-automation](https://github.com/77777kaz77777/linux-environment-automation) repository.
- **The `update` command:** asks which update script to install as `/usr/local/bin/update`, with the one for your distribution pre-selected. It warns you if an older `/usr/local/sbin/update` exists that could run instead.
- **Tool scripts:** a checklist of the scripts in `utils/`, `maintenance/` and `security/` (including `security/clamav/` and `security/hardening/`), none pre-selected. Each one is installed into `/usr/local/bin` without its `.sh` or `.py` extension.

#### TERM: Shell Aliases & Terminal Themes

- Writes aliases (`ll`, `c`, `u` for `sudo update`, and others) and a plain prompt to `~/.bashrc.d/workstation-aliases.sh`. Your existing `~/.bashrc` is kept. If it doesn't already load `~/.bashrc.d`, a loader is added once, with a dated backup.
- Adds the shortcuts (`c`, `u`, `g` and `s`) for fish if it is installed, and for zsh if it is your login shell. `s` shuts the computer down.
- Applies a "Pure White on Black" color scheme to every Konsole profile, creating a default profile if there is none.
- Installs the JetBrainsMono Nerd Font (from the official repositories on Arch and CachyOS, otherwise from GitHub with its checksum verified) and writes an `alacritty.toml` with padding, opacity and colors. Any existing config is backed up first.
- Sets COSMIC Terminal, if installed, to the same font and the dark theme.

#### DESKTOP: Wallpaper and COSMIC Dark Mode

- Only runs when KDE Plasma or COSMIC is detected.
- Turns on dark mode on COSMIC.
- Downloads the wallpapers repository, lets you pick an image, copies it to `~/Pictures/Wallpapers`, and applies it.

### 3. Summary

When it finishes, the script lists anything that failed and where the full log is. It exits with an error code if any step failed.

## Usage

1. Clone the repository and read the script before running it:

   ```bash
   git clone https://github.com/77777kaz77777/linux-environment-automation.git
   cd linux-environment-automation
   less provisioning/setup.sh
   ```

2. Run it with `sudo` from your normal user account:

   ```bash
   sudo bash provisioning/setup.sh
   ```

3. Follow the on-screen menus.
4. Open a new terminal, or run `source ~/.bashrc`, to use the new aliases.

### Options

| Option | What it does |
| --- | --- |
| `-n`, `--dry-run` | Shows what would be done and changes nothing. Works without `sudo`. |
| `-y`, `--yes` | Skips the menus and uses the default choices. Removes the debloat list without asking. |
| `--only STEPS` | Runs only the steps you name, separated by commas, such as `CORE,FLATPAKS`. |
| `--user NAME` | Sets up this user's home folder instead of the one who ran `sudo`. |
| `-h`, `--help` | Shows the help text. |

With `--yes`, no tool scripts or wallpaper are installed, because you have to pick those yourself.

Preview the default choices before a real run:

```bash
bash provisioning/setup.sh --dry-run --yes
```

## Related guides

- [Bash Configuration and Environment Automation Guide](../commands-and-shell/bash-configuration-guide.md)
- [ASUS ROG Zephyrus G15 Setup Guide for Fedora KDE](../../fedora/asus-rog-fedora-setup.md)
- [DNF Package Manager Speed Optimization & Configuration Guide](../package-management/dnf-optimization-and-configuration-guide.md)
