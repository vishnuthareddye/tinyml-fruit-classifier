#!/usr/bin/env python3
"""
Model Deployment Module - TensorFlow Lite Model Inference
"""

import numpy as np
try:
    import tflite_runtime.interpreter as tflite
except ImportError:
    print("[WARNING] tflite_runtime not available, using TensorFlow instead")
    import tensorflow as tf


class ModelDeployment:
    """
    Manages TensorFlow Lite model loading and inference
    """
    
    def __init__(self, model_path):
        """
        Initialize model
        
        Args:
            model_path (str): Path to .tflite model file
        """
        self.model_path = model_path
        
        try:
            # Try to use tflite_runtime first (lighter weight)
            self.interpreter = tflite.Interpreter(model_path=model_path)
        except:
            # Fall back to TensorFlow
            self.interpreter = tf.lite.Interpreter(model_path=model_path)
        
        # Allocate tensors
        self.interpreter.allocate_tensors()
        
        # Get input and output details
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()
        
        print(f"[INFO] Model loaded: {model_path}")
        print(f"[INFO] Input shape: {self.input_details[0]['shape']}")
        print(f"[INFO] Output shape: {self.output_details[0]['shape']}")
    
    def inference(self, input_data):
        """
        Run inference on input data
        
        Args:
            input_data (numpy.ndarray): Input tensor
            
        Returns:
            numpy.ndarray: Output predictions
        """
        # Ensure input is correct type
        if self.input_details[0]['dtype'] == np.float32:
            input_data = input_data.astype(np.float32)
        else:
            input_data = input_data.astype(np.uint8)
        
        # Reshape if necessary
        input_data = np.expand_dims(input_data, axis=0)
        
        # Set input tensor
        self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
        
        # Run inference
        self.interpreter.invoke()
        
        # Get output tensor
        output_data = self.interpreter.get_tensor(self.output_details[0]['index'])
        
        return output_data[0]  # Remove batch dimension
