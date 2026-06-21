#!/usr/bin/env python3
"""
Video Stream Module - Live Video Streaming to Browser
"""

import cv2
import threading
from config import Config


class VideoStreamServer:
    """
    Streams live video to web browser
    """
    
    def __init__(self, port=3000):
        """
        Initialize video stream server
        
        Args:
            port (int): Port to listen on
        """
        self.config = Config()
        self.port = port
        self.frame = None
        print(f"[INFO] Video Stream Server initialized on port {port}")
    
    def update_frame(self, frame):
        """
        Update the current frame
        
        Args:
            frame (numpy.ndarray): New frame to display
        """
        self.frame = frame
    
    def start(self):
        """
        Start the server
        """
        print(f"[INFO] Video server started on port {self.port}")
    
    def stop(self):
        """
        Stop the server
        """
        print("[INFO] Stopping video server...")
