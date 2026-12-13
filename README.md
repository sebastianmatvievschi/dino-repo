# Dino Run — Offline Terminal Chrome Dino for Linux

![Dino Run Gameplay Preview](preview.png)

A fast, lightweight, 100% offline terminal recreation of the classic Google Chrome T-Rex runner game built in Python (`curses`). Features smooth animation, dynamic day/night cycles, multi-height pterodactyls, scrolling desert pebbles, drifting clouds, milestone score flashes, a live run timer, and persistent high scores—packaged natively for every major Linux distribution family.

---

## How to Play

Launch the game from any terminal window (`foot`, `kitty`, `alacritty`, `gnome-terminal`, `konsole`, or TTY):

```bash
dino
```

### Controls

| Key | Action |
| :--- | :--- |
| **`Space`** / **`Up Arrow`** / **`W`** | Jump over cacti and low-flying birds |
| **`Down Arrow`** / **`S`** | Duck under mid-height birds (or fast-drop while mid-air) |
| **`Esc`** / **`P`** | Pause or resume your current run (freezes the timer) |
| **`R`** | Instant restart on the Game Over screen |
| **`Q`** | Quit back to the terminal |

### Gameplay & Mechanics
* **Progressive Speed & Milestone Flashes:** Your T-Rex accelerates smoothly as your score climbs. Every **100 points**, the score counter flashes to celebrate your milestone.
* **Day / Night Sky Cycle:** Every **1,000 points**, the sky shifts between bright **Day Mode** and dimmed **Night Mode**.
* **2,000+ Point Challenge (Pterodactyls & Cluster Cacti):** Once you pass **2,000 points**, larger cactus clusters and flapping pterodactyls enter the desert at two distinct altitudes:
  * **Mid-Altitude Birds:** Fly at standing head height—press **`Down Arrow`** to duck cleanly underneath or **`Space`** to leap over.
  * **High-Altitude Birds:** Fly high enough that a standing T-Rex runs safely underneath—jumping carelessly into the upper lane will catch you mid-air!
* **Live Timer & Persistent High Score:** Tracks your active survival time (`MM:SS`) in the top bar and automatically saves your all-time best score locally to `~/.local/share/dino_highscore`.

---

## Installation (All Linux Distributions)

### Option A: One-Command Universal Auto-Installer
Download or extract the release bundle and run `install.sh`—it automatically detects your package manager (`pacman`, `apt`, `dnf`, `zypper`, `emerge`, `installpkg`, `apk`, or `xbps-install`) and installs the native package:

```bash
chmod +x install.sh
./install.sh
```

---

### Option B: Install via Package Manager Repository (GitHub Pages)

#### 1. Arch Linux / CachyOS / EndeavourOS / Manjaro (`pacman`)
Add the repository to `/etc/pacman.conf`:
```ini
[local-dino]
SigLevel = Optional TrustAll
Server = https://github.io
```
Sync and install:
```bash
sudo pacman -Sy dino-run
```

#### 2. Debian / Ubuntu / Kali / Linux Mint / Pop!_OS (`apt`)
Add the repository source and install:
```bash
echo "deb [trusted=yes] https://github.io ./" | sudo tee /etc/apt/sources.list.d/dino.list
sudo apt update && sudo apt install dino-run
```

#### 3. Fedora / Nobara / RHEL (`dnf`)
Add the YUM/DNF repository and install:
```bash
printf "[dino-run]\nname=Dino Run Repo\nbaseurl=https://github.io" | sudo tee /etc/yum.repos.d/dino.repo
sudo dnf install dino-run
```

#### 4. openSUSE / SUSE (`zypper`)
```bash
sudo zypper addrepo --no-gpgcheck https://github.io dino-run
sudo zypper refresh && sudo zypper install dino-run
```

---

### Option C: Direct Offline Package File Installation

| Linux Distribution Family | Package File | Manual Install Command |
| :--- | :--- | :--- |
| **Arch / CachyOS / Manjaro** | `dino-run-1.0.0-1-any.pkg.tar.zst` | `sudo pacman -U dino-run-1.0.0-1-any.pkg.tar.zst` |
| **Debian / Ubuntu / Mint** | `dino-run_1.0.0_all.deb` | `sudo apt install ./dino-run_1.0.0_all.deb` |
| **Fedora / RHEL / openSUSE** | `dino-run-1.0.0-1.noarch.rpm` | `sudo dnf install ./dino-run-1.0.0-1.noarch.rpm` |
| **Gentoo / Calculate Linux** | `dino-run-1.0.0.ebuild` / `.tbz2` | `sudo tar -xjvf dino-run-1.0.0.tbz2 -C /` |
| **Slackware** | `dino-run-1.0.0-noarch-1.txz` | `sudo installpkg dino-run-1.0.0-noarch-1.txz` |
| **Alpine Linux** | `dino-run-1.0.0-r0.apk` | `sudo apk add --allow-untrusted dino-run-1.0.0-r0.apk` |
| **Void Linux** | `dino-run-1.0.0_1.noarch.xbps` | `sudo tar -xJvf dino-run-1.0.0_1.noarch.xbps -C /` |
| **Any Linux (Universal)** | `dino-run-1.0.0-linux-universal.tar.gz` | `sudo tar -xzvf dino-run-1.0.0-linux-universal.tar.gz -C /` |

---

## License

Released under the [MIT License](LICENSE).
