# Software Setup Guide

## Quick Installation

```bash
cd tinyml-fruit-classifier
chmod +x installation.sh
./installation.sh
```

## Manual Installation

### Step 1: Update System
```bash
sudo apt-get update
sudo apt-get upgrade -y
```

### Step 2: Install Python
```bash
sudo apt-get install -y python3-pip python3-dev
```

### Step 3: Install Requirements
```bash
pip3 install -r requirements.txt
```

### Step 4: Install I2C Tools
```bash
sudo apt-get install i2c-tools
pip3 install smbus-cffi==0.5.1
```

## Verify Installation

```bash
# Test Python imports
python3 -c "import cv2; print('OpenCV OK')"
python3 -c "import numpy; print('NumPy OK')"
python3 -c "import tflite_runtime; print('TFLite OK')"
```

## Run Application

```bash
sudo python3 src/main.py
```

## View Live Stream

Open browser: `http://localhost:3000`
