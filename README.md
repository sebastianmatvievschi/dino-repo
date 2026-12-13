rm -rf /tmp/dino-repo
gh repo clone sebastianmatvievschi/dino-repo /tmp/dino-repo

python3 -c '
base = "https://github.com"
pages = "https://github.io"

readme = f"""# Dino Run — Offline Terminal Chrome Dino for Linux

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

## Part 2: Wi-Fi / Network Installation (Online)

Use these methods when connected to Wi-Fi or Ethernet to download and install `dino-run` directly from GitHub.

### 2A. Direct Wi-Fi / Network One-Liner (`curl` / `wget`)

| Linux Distribution Family | Direct Online Install Command |
| :--- | :--- |
| **Arch / CachyOS / Manjaro** | `curl -LO {base}/dino-run-1.0.0-1-any.pkg.tar.zst && sudo pacman -U --noconfirm dino-run-1.0.0-1-any.pkg.tar.zst` |
| **Debian / Ubuntu / Mint** | `curl -LO {base}/dino-run_1.0.0_all.deb && sudo apt update && sudo apt install -y ./dino-run_1.0.0_all.deb` |
| **Fedora / RHEL / openSUSE** | `curl -LO {base}/dino-run-1.0.0-1.noarch.rpm && sudo dnf install -y ./dino-run-1.0.0-1.noarch.rpm` |
| **Gentoo / Calculate Linux** | `curl -L {base}/dino-run-1.0.0.tbz2 \\| sudo tar -xj -C /` |
| **Slackware** | `curl -LO {base}/dino-run-1.0.0-noarch-1.txz && sudo installpkg dino-run-1.0.0-noarch-1.txz` |
| **Alpine Linux** | `wget {base}/dino-run-1.0.0-r0.apk && sudo apk add --allow-untrusted dino-run-1.0.0-r0.apk` |
| **Void Linux** | `curl -L {base}/dino-run-1.0.0_1.noarch.xbps \\| sudo tar -xJ -C /` |
| **Any Linux (Universal)** | `curl -L {base}/dino-run-1.0.0-linux-universal.tar.gz \\| sudo tar -xz -C /` |

### 2B. Package Manager Repository Setup (GitHub Pages)

* **Arch / CachyOS (`/etc/pacman.conf`):**
  ```ini
  [local-dino]
  SigLevel = Optional TrustAll
  Server = {pages}
  ```
  Run: `sudo pacman -Sy dino-run`

* **Debian / Ubuntu / Mint:**
  ```bash
  echo "deb [trusted=yes] {pages} ./" | sudo tee /etc/apt/sources.list.d/dino.list
  sudo apt update && sudo apt install dino-run
  ```

* **Fedora / RHEL:**
  ```bash
  printf "[dino-run]\\nname=Dino Run Repo\\nbaseurl={pages}\\nenabled=1\\ngpgcheck=0\\n" | sudo tee /etc/yum.repos.d/dino.repo
  sudo dnf install dino-run
  ```

* **openSUSE / SUSE:**
  ```bash
  sudo zypper addrepo --no-gpgcheck {pages} dino-run
  sudo zypper refresh && sudo zypper install dino-run
  ```

---

## License

Released under the [MIT License](LICENSE).
"""
open("/tmp/dino-repo/README.md", "w").write(readme)
'

cp /tmp/dino-repo/README.md ~/dino-packages/out/README.md
cd /tmp/dino-repo
git add README.md
git commit -m "Organize README into Offline and Wi-Fi/Network install sections"
git push
