#!/bin/bash
clear
echo "Menginstall TantozNet Tools..."
pkg update -y
pkg install python -y
pkg install speedtest-cli -y
pkg install curl -y
chmod +x netcheck.py
echo ""
echo "SUKSES BOS! Ketik ini buat jalanin:"
echo "python3 netcheck.py"
