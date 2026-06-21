#!/bin/bash

# TinyML Fruit Classifier - Installation Script

echo "========================================"
echo "TinyML Fruit Classifier Setup"
echo "========================================"

sudo apt-get update
sudo apt-get upgrade -y
sudo apt-get install -y python3-pip python3-dev
pip3 install -r requirements.txt

echo ""
echo "Installation Complete!"
echo ""
echo "Next steps:"
echo "1. Download trained model from Edge Impulse"
echo "2. Place model in models/ directory"
echo "3. Run: python3 src/main.py"
echo ""
