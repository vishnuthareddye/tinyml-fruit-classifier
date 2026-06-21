# TinyML Fruit & Vegetable Classification System

**A Smart Supermarket Billing Solution using Raspberry Pi and Machine Learning**

## 📋 Project Overview

This project implements an automated fruit and vegetable identification system for supermarket billing using **Raspberry Pi** and **TinyML (Tiny Machine Learning)**. The system reduces human interaction with billing systems by automatically identifying produce through computer vision.

### Problem Statement
- UK supermarkets lose £1.6 billion annually due to theft at self-checkout counters
- Manual fruit/vegetable identification is time-consuming and error-prone
- Need for automated, low-cost, intelligent billing solution

### Solution
Deploy a lightweight ML model on Raspberry Pi to:
- ✅ Identify fruits and vegetables automatically
- ✅ Reduce human-computer interaction
- ✅ Speed up checkout process
- ✅ Prevent theft and inventory loss
- ✅ Enhance shopping experience

---

## 🎯 Features

- **Real-time Fruit/Vegetable Detection** using Raspberry Pi Camera
- **Edge AI Processing** with TinyML and MobileNetV2
- **Cloud Training** via Edge Impulse Studio
- **Live Video Stream** monitoring on browser
- **LCD Display** for real-time classification results
- **I2C Communication** for peripheral interfacing
- **Zero-Code Deployment** with Edge Impulse integration

---

## 🛠️ Hardware Requirements

| Component | Specification |
|-----------|---------------|
| **Microcontroller** | Raspberry Pi 3 Model B+ |
| **Camera** | 5MP Camera Module with CSI connector |
| **Display** | 16x2 LCD with I2C backpack |
| **Interface** | I2C (PCF8574 controller) |
| **Power Supply** | 2.5A Micro USB |
| **Operating System** | Raspberry Pi OS |

---

## 💻 Software Requirements

| Software | Version | Purpose |
|----------|---------|----------|
| **Raspberry Pi OS** | Latest | Operating System |
| **Python** | 3.7+ | Scripting & ML Integration |
| **TensorFlow Lite** | Latest | ML Model Runtime |
| **Edge Impulse CLI** | Latest | Model Training & Deployment |
| **OpenCV** | Latest | Image Processing |
| **Node.js** | 12.x+ | Edge Impulse Installation |
| **GStreamer** | 1.0+ | Video Stream Processing |

---

## 📁 Project Structure

```
tinyml-fruit-classifier/
├── README.md                           # Main documentation
├── HARDWARE_SETUP.md                   # Hardware connection guide
├── SOFTWARE_SETUP.md                   # Software installation guide
│
├── src/
│   ├── main.py                         # Main application runner
│   ├── camera_capture.py               # Camera initialization & image capture
│   ├── model_deployment.py             # TensorFlow Lite model loading
│   ├── classification.py               # Fruit/vegetable classification logic
│   ├── lcd_display.py                  # LCD I2C communication & display
│   ├── video_stream.py                 # Live browser video streaming
│   └── config.py                       # Configuration & constants
│
├── models/
│   ├── labels.txt                      # Class labels (Onion, Potato, etc.)
│   └── model_info.txt                  # Model metadata
│
├── requirements.txt                    # Python dependencies
├── installation.sh                     # Automated installation script
└── run_application.sh                  # Application startup script
```

---

## 🚀 Quick Start

### 1. Hardware Setup
```bash
# Connect Camera Module to CSI port
# Connect LCD I2C to GPIO pins (SDA=GPIO2, SCL=GPIO3)
# Connect Power Supply (2.5A)
```

### 2. Installation
```bash
git clone https://github.com/vishnuthareddye/tinyml-fruit-classifier.git
cd tinyml-fruit-classifier
chmod +x installation.sh
./installation.sh
```

### 3. Run Application
```bash
python src/main.py
```

### 4. View Live Stream
Open browser: `http://localhost:3000`

---

## 📚 Documentation

- **HARDWARE_SETUP.md** - Complete hardware connection guide
- **SOFTWARE_SETUP.md** - Detailed software installation steps

---

## 🎓 Author

**Vishnu Thareddye**  
Diploma Final Year Project (2023-2024)

---

## 📄 License

MIT License - Open source for educational and commercial use
