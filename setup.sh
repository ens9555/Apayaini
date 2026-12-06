#!/usr/bin/env bash
# Setup sekali jalan untuk GitHub Codespaces (Ubuntu/Debian)
# Copyright (c) 2026 MASENS
set -e

echo "[1/3] Memasang Google Chrome..."
sudo apt-get update -y
wget -q -O /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt-get install -y /tmp/chrome.deb
rm -f /tmp/chrome.deb

echo "[2/3] Memasang selenium..."
pip install -r requirements.txt

echo "[3/3] Selesai. Jalankan: python kirim_wa_codespace.py"
