#!/bin/bash

echo ""
echo " ╔══════════════════════════════════════════╗"
echo " ║     J.A.R.V.I.S  LAUNCHER               ║"
echo " ║     Just A Rather Very Intelligent System ║"
echo " ╚══════════════════════════════════════════╝"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo " [ERROR] Python3 not found. Install it first."
    exit 1
fi

# Install deps
echo " Installing dependencies..."
pip3 install -r requirements.txt --quiet

echo " Starting J.A.R.V.I.S..."
echo ""

python3 jarvis.py
