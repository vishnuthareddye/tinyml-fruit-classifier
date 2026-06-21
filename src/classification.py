#!/usr/bin/env python3
"""
Classification Module - Fruit and Vegetable Classification Logic
"""

import cv2
import numpy as np
from config import Config


class FruitClassifier:
    """
    Handles fruit and vegetable classification
    """
    
    def __init__(self, model, labels_path):
        """
        Initialize classifier
        
        Args:
            model: TensorFlow Lite model instance
            labels_path (str): Path to labels file
        """
        self.config = Config()
        self.model = model
        self.labels = self._load_labels(labels_path)
        
    def _load_labels(self, labels_path):
        """
        Load class labels from file
        
        Args:
            labels_path (str): Path to labels file
            
        Returns:
            list: List of class labels
        """
        labels = []
        try:
            with open(labels_path, 'r') as f:
                labels = [line.strip() for line in f.readlines()]
            print(f"[INFO] Loaded {len(labels)} class labels")
        except FileNotFoundError:
            print(f"[WARNING] Labels file not found: {labels_path}")
            labels = self.config.CLASS_LABELS
        
        return labels
    
    def preprocess_frame(self, frame):
        """
        Preprocess frame for model inference
        
        Args:
            frame (numpy.ndarray): Raw camera frame
            
        Returns:
            numpy.ndarray: Preprocessed frame
        """
        # Resize to model input size
        resized = cv2.resize(frame, (self.config.INPUT_WIDTH, self.config.INPUT_HEIGHT))
        
        # Normalize pixel values to [0, 1]
        normalized = resized.astype(np.float32) / 255.0
        
        return normalized
    
    def classify(self, predictions):
        """
        Classify based on model predictions
        
        Args:
            predictions (numpy.ndarray): Model output predictions
            
        Returns:
            tuple: (class_name, confidence_percentage)
        """
        # Get the index of maximum prediction
        max_index = np.argmax(predictions)
        confidence = float(predictions[max_index])
        
        # Get class name
        if max_index < len(self.labels):
            class_name = self.labels[max_index]
        else:
            class_name = "Unknown"
        
        # Convert to percentage
        confidence_percentage = confidence * 100
        
        return class_name, confidence_percentage
