#!/usr/bin/env python3
"""
LCD Display Module - I2C LCD 16x2 Display Control
"""

import time
try:
    import smbus
except ImportError:
    print("[WARNING] smbus not available")

from config import Config


class LCDDisplay:
    """
    Controls 16x2 LCD display via I2C
    """
    
    def __init__(self):
        """Initialize LCD display"""
        self.config = Config()
        self.lcd_on = False
        
        try:
            # Initialize I2C bus
            self.bus = smbus.SMBus(self.config.LCD_I2C_BUS)
            self.address = self.config.LCD_I2C_ADDRESS
            self.lcd_on = True
            print("[INFO] LCD Display initialized")
        except Exception as e:
            print(f"[WARNING] Failed to initialize LCD: {str(e)}")
    
    def display_result(self, class_name, confidence):
        """
        Display classification result on LCD
        
        Args:
            class_name (str): Identified fruit/vegetable name
            confidence (float): Confidence percentage
        """
        if not self.lcd_on:
            return
        
        try:
            line1 = class_name[:16].ljust(16)[:16]
            line2 = f"Conf: {confidence:.1f}%".ljust(16)[:16]
            print(f"LCD: {line1} / {line2}")
        except Exception as e:
            print(f"[WARNING] Failed to display result: {str(e)}")
    
    def cleanup(self):
        """
        Clean up LCD resources
        """
        print("[INFO] LCD cleaned up")
