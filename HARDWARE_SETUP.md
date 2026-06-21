# Hardware Setup Guide

## Camera Module Connection

### Steps:
1. Power off Raspberry Pi
2. Locate Camera Module port (between USB and HDMI)
3. Gently pull up plastic clip
4. Insert ribbon cable (blue side toward HDMI, connectors face down)
5. Push clip back down
6. Power on Raspberry Pi

### Enable Camera:
```bash
sudo raspi-config
# Navigate to: Interfaces → Camera → Enable
sudo reboot
```

### Test Camera:
```bash
libcamera-jpeg -o test.jpg
```

---

## LCD I2C Connection

### Pin Connections:
```
LCD I2C Module          Raspberry Pi GPIO
VCC (Red)          →    Pin 2 (5V)
GND (Black)        →    Pin 6 (GND)
SDA (Green)        →    Pin 3 (GPIO2)
SCL (Yellow)       →    Pin 5 (GPIO3)
```

### Enable I2C:
```bash
sudo raspi-config
# Navigate to: Interfaces → I2C → Enable
sudo reboot
```

### Test I2C:
```bash
sudo apt-get install i2c-tools
i2cdetect -y 1
# Should show LCD at 0x27
```

---

## Power Supply

- **Minimum**: 2.5A Micro USB
- **Recommended**: Quality power supply (avoid cheap cables)
- **Total Power**: ~4-5W during inference
