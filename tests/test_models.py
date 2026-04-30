#!/usr/bin/env python3
"""
Unit tests for model components
Run with: python -m pytest tests/test_models.py -v
"""

import unittest
import torch
import numpy as np
from inference.load_models import load_all_models
from inference.run_pipeline import run_pipeline
from inference.health_state import health_state_to_app


class TestModelLoading(unittest.TestCase):
    """Test model loading and initialization"""
    
    @classmethod
    def setUpClass(cls):
        """Load models once for all tests"""
        cls.models = load_all_models()
    
    def test_encoder_loaded(self):
        """Test that encoder model loads"""
        self.assertIsNotNone(self.models['encoder'])
    
    def test_htn_model_loaded(self):
        """Test that HTN model loads"""
        self.assertIsNotNone(self.models['htn'])
    
    def test_cvd_model_loaded(self):
        """Test that CVD model loads"""
        self.assertIsNotNone(self.models['cvd'])
    
    def test_activity_model_loaded(self):
        """Test that activity model loads"""
        self.assertIsNotNone(self.models['activity_model'])
    
    def test_t2d_model_loaded(self):
        """Test that T2D wrapper loads"""
        self.assertIsNotNone(self.models['t2d'])


class TestInference(unittest.TestCase):
    """Test inference pipeline"""
    
    @classmethod
    def setUpClass(cls):
        cls.models = load_all_models()
    
    def test_inference_with_standard_input(self):
        """Test inference with standard input shape"""
        data = torch.randn(128, 10)
        result = run_pipeline(data, self.models)
        
        self.assertIsNotNone(result)
        self.assertIn('stress', result)
        self.assertIn('activity', result)
        self.assertIn('diseases', result)
    
    def test_inference_output_ranges(self):
        """Test that outputs are in valid ranges"""
        data = torch.randn(128, 10)
        result = run_pipeline(data, self.models)
        
        # Check stress range
        self.assertGreaterEqual(result['stress'], 0.0)
        self.assertLessEqual(result['stress'], 1.0)
        
        # Check activity range
        self.assertGreaterEqual(result['activity'], 0.0)
        self.assertLessEqual(result['activity'], 1.0)
    
    def test_inference_with_zeros(self):
        """Test inference with zero input"""
        data = torch.zeros(128, 10)
        result = run_pipeline(data, self.models)
        
        self.assertIsNotNone(result)
        # Should not crash with zeros
    
    def test_inference_with_large_values(self):
        """Test inference with large input values"""
        data = torch.ones(128, 10) * 1000
        result = run_pipeline(data, self.models)
        
        self.assertIsNotNone(result)
        # Should handle large values gracefully
    
    def test_disease_risk_ranges(self):
        """Test that disease risk scores are in valid range"""
        data = torch.randn(128, 10)
        result = run_pipeline(data, self.models)
        
        for disease_name in ['htn', 'cvd', 't2d']:
            if result['diseases'][disease_name] is not None:
                risk = result['diseases'][disease_name]['risk']
                self.assertGreaterEqual(risk, 0.0)
                self.assertLessEqual(risk, 1.0)


class TestOutputFormatting(unittest.TestCase):
    """Test output formatting for app"""
    
    @classmethod
    def setUpClass(cls):
        cls.models = load_all_models()
    
    def test_app_output_structure(self):
        """Test that app output has correct structure"""
        data = torch.randn(128, 10)
        health_state = run_pipeline(data, self.models)
        app_output = health_state_to_app(health_state)
        
        # Check required fields
        self.assertIn('stress_level', app_output)
        self.assertIn('activity_level', app_output)
        self.assertIn('risks', app_output)
    
    def test_stress_level_values(self):
        """Test stress level values are valid"""
        data = torch.randn(128, 10)
        health_state = run_pipeline(data, self.models)
        app_output = health_state_to_app(health_state)
        
        self.assertIn(app_output['stress_level'], ['low', 'moderate', 'high'])
    
    def test_activity_level_values(self):
        """Test activity level values are valid"""
        data = torch.randn(128, 10)
        health_state = run_pipeline(data, self.models)
        app_output = health_state_to_app(health_state)
        
        self.assertIn(app_output['activity_level'], ['low', 'normal'])


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling"""
    
    @classmethod
    def setUpClass(cls):
        cls.models = load_all_models()
    
    def test_single_sample_input(self):
        """Test with single sample"""
        data = torch.randn(1, 10)
        result = run_pipeline(data, self.models)
        self.assertIsNotNone(result)
    
    def test_1d_input_auto_reshape(self):
        """Test that 1D input is auto-reshaped"""
        data = torch.randn(10)
        result = run_pipeline(data, self.models)
        self.assertIsNotNone(result)
    
    def test_numpy_array_input(self):
        """Test that numpy arrays are handled"""
        data = np.random.randn(128, 10)
        result = run_pipeline(data, self.models)
        self.assertIsNotNone(result)
    
    def test_batch_processing(self):
        """Test processing multiple windows"""
        results = []
        for _ in range(5):
            data = torch.randn(128, 10)
            result = run_pipeline(data, self.models)
            results.append(result)
        
        self.assertEqual(len(results), 5)
        for result in results:
            self.assertIsNotNone(result)


if __name__ == '__main__':
    unittest.main()
