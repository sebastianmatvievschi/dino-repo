# Dino Run — Offline Terminal Chrome Dino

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

---

## Part 1: Offline Installation (No Internet Needed)

Use these methods when you already downloaded `dino-run-1.0.0-all-distros.zip` (or `.tar.gz`) onto a USB drive or offline PC.

### 1A. Offline Auto-Installer (`install.sh`)
Extract the archive and run `install.sh`—it automatically detects your Linux distribution and installs the matching offline package:
```bash
unzip dino-run-1.0.0-all-distros.zip
chmod +x install.sh
./install.sh
```

### 1B. Offline Manual Package Table

| Linux Distribution Family | Offline Package File | Manual Install Command |
| :--- | :--- | :--- |
| **Arch / CachyOS / Manjaro** | `dino-run-1.0.0-1-any.pkg.tar.zst` | `sudo pacman -U dino-run-1.0.0-1-any.pkg.tar.zst` |
| **Debian / Ubuntu / Mint** | `dino-run_1.0.0_all.deb` | `sudo apt install ./dino-run_1.0.0_all.deb` |
| **Fedora / RHEL / openSUSE** | `dino-run-1.0.0-1.noarch.rpm` | `sudo dnf install ./dino-run-1.0.0-1.noarch.rpm` |
| **Gentoo / Calculate Linux** | `dino-run-1.0.0.tbz2` | `sudo tar -xjvf dino-run-1.0.0.tbz2 -C /` |
| **Slackware** | `dino-run-1.0.0-noarch-1.txz` | `sudo installpkg dino-run-1.0.0-noarch-1.txz` |
| **Alpine Linux** | `dino-run-1.0.0-r0.apk` | `sudo apk add --allow-untrusted dino-run-1.0.0-r0.apk` |
| **Void Linux** | `dino-run-1.0.0_1.noarch.xbps` | `sudo tar -xJvf dino-run-1.0.0_1.noarch.xbps -C /` |
| **Any Linux (Universal)** | `dino-run-1.0.0-linux-universal.tar.gz` | `sudo tar -xzvf dino-run-1.0.0-linux-universal.tar.gz -C /` |

---

## Part 2: Wi-Fi / Network Installation (Standard Package Managers)

Connected to Wi-Fi or Ethernet? Install `dino-run` using your distribution'\''s normal package manager command once the repository is added.

### 2A. Normal Package Manager Install Commands

| Linux Distribution Family | Package Manager | Normal Install Command |
| :--- | :--- | :--- |
| **Arch / CachyOS / EndeavourOS / Manjaro** | `pacman` | `sudo pacman -S dino-run` |
| **Arch / CachyOS (`PKGBUILD`)** | `PKGBUILD` / `.SRCINFO` | `curl -fLO https://raw.githubusercontent.com/sebastianmatvievschi/dino-repo/main/PKGBUILD/dino-repo/main/dino-repo/main/PKGBUILD && makepkg -si` |
| **Debian / Ubuntu / Kali / Mint / Pop!_OS** | `apt` | `sudo apt install dino-run` |
| **Fedora / Nobara / RHEL** | `dnf` | `sudo dnf install dino-run` |
| **openSUSE / SUSE** | `zypper` | `sudo zypper install dino-run` |
| **Gentoo / Calculate Linux** | `emerge` | `sudo emerge games-arcade/dino-run` |
| **Alpine Linux** | `apk` | `sudo apk add dino-run` |
| **Void Linux** | `xbps-install` | `sudo xbps-install -S dino-run` |
| **Slackware** | `installpkg` | `sudo installpkg dino-run-1.0.0-noarch-1.txz` |

### 2B. One-Time Repository Setup (Required Before Using `pacman` / `apt` / `dnf` / `zypper`)

* **Arch / CachyOS (`/etc/pacman.conf`):**
  ```ini
  [local-dino]
  SigLevel = Optional TrustAll
  Server = https://sebastianmatvievschi.github.io/dino-repo
  ```
  Then run: `sudo pacman -Sy dino-run`

* **Debian / Ubuntu / Mint:**
  ```bash
  echo "deb [trusted=yes] https://sebastianmatvievschi.github.io/dino-repo ./" | sudo tee /etc/apt/sources.list.d/dino.list
  sudo apt update && sudo apt install dino-run
  ```

* **Fedora / RHEL:**
  ```bash
  printf "[dino-run]\\nname=Dino Run Repo\\nbaseurl=https://sebastianmatvievschi.github.io/dino-repo\\nenabled=1\\ngpgcheck=0\\n" | sudo tee /etc/yum.repos.d/dino.repo
  sudo dnf install dino-run
  ```

* **openSUSE / SUSE:**
  ```bash
  sudo zypper addrepo --no-gpgcheck https://sebastianmatvievschi.github.io/dino-repo dino-run
  sudo zypper refresh && sudo zypper install dino-run
  ```

---

## License

Released under the [MIT License](LICENSE).

---

## Part 3: Windows, macOS & BSD Installation

### Native Package Managers Across All 3 Non-Linux OS Families

* **Windows 10 / 11 (`winget`):**
  ```powershell
  curl -LO https://raw.githubusercontent.com/sebastianmatvievschi/dino-repo/main/PKGBUILD/dino-repo/main/SebastianMatvievschi.DinoRun.yaml/SebastianMatvievschi.DinoRun.yaml
  winget settings --enable LocalManifestFiles
  winget install --manifest SebastianMatvievschi.DinoRun.yaml
  ```
* **macOS (`brew` — Homebrew Tap / Formula):**
  ```bash
  brew install https://raw.githubusercontent.com/sebastianmatvievschi/dino-repo/main/PKGBUILD/dino-repo/main/SebastianMatvievschi.DinoRun.yaml/dino-run.rb
  ```
* **FreeBSD / GhostBSD / DragonFlyBSD (`pkg` repository):**
  ```sh
  sudo mkdir -p /usr/local/etc/pkg/repos
  printf "dino: { url: "https://sebastianmatvievschi.github.io/dino-repo", enabled: yes }
" | sudo tee /usr/local/etc/pkg/repos/dino.conf
  sudo pkg update && sudo pkg install -y dino-run
  ```
* **OpenBSD & NetBSD (`pkg_add` / `pkgin` tarball):**
  ```sh
  ftp https://raw.githubusercontent.com/sebastianmatvievschi/dino-repo/main/PKGBUILD/dino-repo/main/SebastianMatvievschi.DinoRun.yaml/dino-run-1.0.0-openbsd-netbsd.tgz && doas tar -xzvf dino-run-1.0.0-openbsd-netbsd.tgz -C /
  ```
