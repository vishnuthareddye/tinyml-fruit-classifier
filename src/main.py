#!/usr/bin/env python3
"""
Main Application - TinyML Fruit & Vegetable Classifier
Raspberry Pi Based Supermarket Billing System
"""

import os
import sys
import cv2
import time
import threading
from config import Config
from camera_capture import CameraCapture
from model_deployment import ModelDeployment
from classification import FruitClassifier
from lcd_display import LCDDisplay
from video_stream import VideoStreamServer


class FruitClassificationApp:
    """
    Main application class for fruit and vegetable classification
    """
    
    def __init__(self):
        """Initialize application components"""
        print("[INFO] Initializing Fruit Classification System...")
        
        # Load configuration
        self.config = Config()
        
        # Initialize camera
        print("[INFO] Initializing Camera Module...")
        self.camera = CameraCapture()
        
        # Load ML model
        print("[INFO] Loading TensorFlow Lite Model...")
        self.model = ModelDeployment(self.config.MODEL_PATH)
        
        # Initialize classifier
        print("[INFO] Setting up Classifier...")
        self.classifier = FruitClassifier(self.model, self.config.LABELS_PATH)
        
        # Initialize LCD display
        print("[INFO] Initializing LCD Display...")
        self.lcd = LCDDisplay()
        
        # Initialize video stream server
        print("[INFO] Starting Video Stream Server...")
        self.stream_server = VideoStreamServer(port=self.config.STREAM_PORT)
        
        # Flag for running state
        self.running = True
        
    def inference_loop(self):
        """
        Main inference loop - continuously capture and classify
        """
        print("[INFO] Starting Inference Loop...")
        frame_count = 0
        start_time = time.time()
        
        while self.running:
            try:
                # Capture frame from camera
                frame = self.camera.capture_frame()
                
                if frame is None:
                    print("[ERROR] Failed to capture frame")
                    continue
                
                # Preprocess frame for model
                processed_frame = self.classifier.preprocess_frame(frame)
                
                # Run inference
                start_inference = time.time()
                predictions = self.model.inference(processed_frame)
                inference_time = time.time() - start_inference
                
                # Get classification result
                class_name, confidence = self.classifier.classify(predictions)
                
                # Display on LCD
                self.lcd.display_result(class_name, confidence)
                
                # Prepare frame for streaming
                display_frame = cv2.putText(
                    frame.copy(),
                    f"{class_name} - {confidence:.1f}%",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )
                
                # Send to video stream server
                self.stream_server.update_frame(display_frame)
                
                # Log results
                frame_count += 1
                if frame_count % 10 == 0:
                    fps = frame_count / (time.time() - start_time)
                    print(f"[INFO] FPS: {fps:.2f} | Class: {class_name} | Confidence: {confidence:.1f}% | Inference: {inference_time*1000:.1f}ms")
                
                # Small delay
                time.sleep(0.1)
                
            except Exception as e:
                print(f"[ERROR] Inference loop error: {str(e)}")
                continue
    
    def start(self):
        """
        Start the application
        """
        print("\n" + "="*60)
        print("  TinyML Fruit & Vegetable Classification System")
        print("  Supermarket Billing Solution")
        print("="*60 + "\n")
        
        # Start inference in separate thread
        inference_thread = threading.Thread(target=self.inference_loop)
        inference_thread.daemon = True
        inference_thread.start()
        
        # Start video stream server
        self.stream_server.start()
        
        # Print instructions
        print(f"\n[INFO] Video Stream Available at: http://localhost:{self.config.STREAM_PORT}")
        print("[INFO] Place fruit/vegetable in front of camera")
        print("[INFO] Press Ctrl+C to exit\n")
        
        # Keep main thread alive
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[INFO] Shutting down...")
            self.stop()
    
    def stop(self):
        """
        Stop the application
        """
        self.running = False
        self.camera.release()
        self.lcd.cleanup()
        self.stream_server.stop()
        print("[INFO] Application stopped")
        sys.exit(0)


if __name__ == "__main__":
    try:
        app = FruitClassificationApp()
        app.start()
    except Exception as e:
        print(f"[FATAL] Application error: {str(e)}")
        sys.exit(1)
