# asusctl Cheat Sheet (ASUS ROG)

Commands to control fans, lighting, and performance profiles on ASUS ROG laptops (GA503RW) with asusctl.

Reference for **asusctl v6.5.0**. Older guides use `asusctl aura static`, `asusctl -k` and `asusctl profile -p`; those forms no longer work.

## Keyboard Lighting (Aura RGB)

### Color Modes & Effects

> **Note:** Hex codes (`ffffff`, `ff0000`) define the color.

- **Static Color (Solid White):**

```bash
asusctl aura effect static -c ffffff
```

- **Breathing Effect Between Red and Black:**

```bash
asusctl aura effect breathe --colour ff0000 --colour2 000000 --speed med
```

- **Rainbow Cycle (Speed: `low`, `med`, `high`):**

```bash
asusctl aura effect rainbow-cycle --speed med
```

- **Turn Keyboard Lights Off:**

```bash
asusctl leds set off
```

### Keyboard Brightness

- **Set Brightness Level (Values: `off`, `low`, `med`, `high`):**

```bash
asusctl leds set med
```

- **Show Current Brightness Level:**

```bash
asusctl leds get
```

- **Cycle Next Lighting Mode:**

```bash
asusctl aura effect --next-mode
```

### Aura Power Behavior

Every state you leave out is turned off.

- **Enable keyboard lights during boot, awake, and sleep:**

```bash
asusctl aura power keyboard --boot --awake --sleep
```

---

## Performance Profiles & Fan Curves

### Power Profiles

Toggle system power delivery and fan behavior (corresponds to physical ROG hotkey).

- **View active profile:**

```bash
asusctl profile get
```

- **List available profiles:**

```bash
asusctl profile list
```

- **Switch to Quiet mode:**

```bash
asusctl profile set Quiet
```

- **Switch to Balanced (Standard) mode:**

```bash
asusctl profile set Balanced
```

- **Switch to Performance mode:**

```bash
asusctl profile set Performance
```

- **Cycle to next profile:**

```bash
asusctl profile next
```

### Custom Fan Curves

- **View enabled fan curves:**

```bash
asusctl fan-curve --get-enabled
```

- **Show the fan curve of the Balanced profile:**

```bash
asusctl fan-curve --mod-profile balanced
```

- **Reset the active profile's fan curve to default:**

```bash
asusctl fan-curve --default
```

---

## Battery Health & System

### Battery Charge Limit

Prolong battery lifespan when plugged in consistently by capping max charge percentage.

- **Limit charge to 80%:**

```bash
asusctl battery limit 80
```

- **Reset to 100% full charge:**

```bash
asusctl battery limit 100
```

- **Charge to 100% once, without changing the limit:**

```bash
asusctl battery oneshot
```

- **View the current charge limit:**

```bash
asusctl battery info
```

### Hardware Status

- **Show system hardware info and tool version:**

```bash
asusctl info
```

- **Show supported hardware features:**

```bash
asusctl info --show-supported
```

---

## Troubleshooting Commands

If the tool stops responding or configurations do not apply, restart the background daemon:

```bash
sudo systemctl restart asusd
```

---

## Related guides

- [ASUS ROG Zephyrus G15 Setup Guide for Fedora KDE](../../fedora/asus-rog-fedora-setup.md)
- [Cardwire Cheat Sheet](cardwire-cheat-sheet.md)
- [Linux Hardware Troubleshooting Cheat Sheet](hardware-troubleshooting-cheat-sheet.md)
