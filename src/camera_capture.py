#!/usr/bin/env python3
"""
Camera Capture Module - Handles Raspberry Pi Camera Module
"""

import cv2
import numpy as np
from config import Config


class CameraCapture:
    """
    Manages camera capture from Raspberry Pi Camera Module
    """
    
    def __init__(self):
        """Initialize camera"""
        self.config = Config()
        
        # Try to open camera
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            raise RuntimeError("Failed to open camera. Check CSI connection.")
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.CAMERA_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, self.config.CAMERA_FPS)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Minimize buffer
        
        print(f"[INFO] Camera initialized: {self.config.CAMERA_WIDTH}x{self.config.CAMERA_HEIGHT} @ {self.config.CAMERA_FPS}FPS")
    
    def capture_frame(self):
        """
        Capture a frame from the camera
        
        Returns:
            numpy.ndarray: Frame from camera or None if failed
        """
        ret, frame = self.cap.read()
        
        if not ret:
            print("[ERROR] Failed to read frame from camera")
            return None
        
        return frame
    
    def release(self):
        """
        Release camera resources
        """
        if self.cap.isOpened():
            self.cap.release()
            print("[INFO] Camera released")
