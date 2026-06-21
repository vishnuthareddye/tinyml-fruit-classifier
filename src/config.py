#!/usr/bin/env python3
"""
Configuration and Constants
"""

import os


class Config:
    """
    Configuration class for the application
    """
    
    # Model Configuration
    MODEL_PATH = os.path.join(os.path.dirname(__file__), '../models/fruit_vegetable_model.tflite')
    LABELS_PATH = os.path.join(os.path.dirname(__file__), '../models/labels.txt')
    
    # Input Configuration
    INPUT_WIDTH = 224
    INPUT_HEIGHT = 224
    INPUT_CHANNELS = 3
    
    # Camera Configuration
    CAMERA_WIDTH = 640
    CAMERA_HEIGHT = 480
    CAMERA_FPS = 30
    
    # LCD Configuration
    LCD_I2C_ADDRESS = 0x27
    LCD_I2C_BUS = 1
    LCD_ROWS = 2
    LCD_COLS = 16
    
    # Classification Configuration
    CONFIDENCE_THRESHOLD = 0.5
    CLASS_LABELS = ['Onion', 'Potato', 'Other Vegetables']
    
    # Server Configuration
    STREAM_PORT = 3000
    STREAM_HOST = '0.0.0.0'
    
    # Inference Configuration
    NUM_THREADS = 4
    NUM_RESULTS = 3
    
    # Paths
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    LOG_DIR = os.path.join(PROJECT_ROOT, 'logs')
    
    def __init__(self):
        """Initialize configuration"""
        # Create log directory if it doesn't exist
        if not os.path.exists(self.LOG_DIR):
            os.makedirs(self.LOG_DIR)
