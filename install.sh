#!/usr/bin/env bash
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Detecting Linux distribution..."
if command -v pacman >/dev/null 2>&1; then
    echo "-> Arch / CachyOS / EndeavourOS / Manjaro detected"
    sudo pacman -U --noconfirm "$DIR"/dino-run-1.0.0-1-any.pkg.tar.zst
elif command -v apt >/dev/null 2>&1; then
    echo "-> Debian / Ubuntu / Kali / Mint / Pop!_OS detected"
    sudo apt update && sudo apt install -y "$DIR"/dino-run_1.0.0_all.deb
elif command -v dnf >/dev/null 2>&1; then
    echo "-> Fedora / Nobara / RHEL detected"
    sudo dnf install -y "$DIR"/dino-run-1.0.0-1.noarch.rpm
elif command -v zypper >/dev/null 2>&1; then
    echo "-> openSUSE / SUSE detected"
    sudo zypper --no-gpg-checks install -y "$DIR"/dino-run-1.0.0-1.noarch.rpm
elif command -v emerge >/dev/null 2>&1; then
    echo "-> Gentoo / Calculate Linux detected"
    sudo tar -xjvf "$DIR"/dino-run-1.0.0.tbz2 -C /
elif command -v installpkg >/dev/null 2>&1; then
    echo "-> Slackware detected"
    sudo installpkg "$DIR"/dino-run-1.0.0-noarch-1.txz
elif command -v apk >/dev/null 2>&1; then
    echo "-> Alpine Linux detected"
    sudo apk add --allow-untrusted "$DIR"/dino-run-1.0.0-r0.apk
elif command -v xbps-install >/dev/null 2>&1; then
    echo "-> Void Linux detected"
    sudo tar -xJvf "$DIR"/dino-run-1.0.0_1.noarch.xbps -C /
elif [[ "$(uname -s)" == "Darwin" ]]; then
    echo "-> macOS detected"
    sudo mkdir -p /usr/local/bin && sudo cp "$DIR"/dino.py /usr/local/bin/dino && sudo chmod +x /usr/local/bin/dino
elif [[ "$(uname -s)" == *BSD* ]]; then
    echo "-> BSD (FreeBSD / OpenBSD / NetBSD) detected"
    sudo mkdir -p /usr/local/bin && sudo cp "$DIR"/dino.py /usr/local/bin/dino && sudo chmod +x /usr/local/bin/dino
else
    echo "-> Generic / Indie Linux detected (using universal tarball)"
    sudo tar -xzvf "$DIR"/dino-run-1.0.0-linux-universal.tar.gz -C /
fi

echo "Done! Type 'dino' in your terminal to play."
