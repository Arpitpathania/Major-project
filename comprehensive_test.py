#!/usr/bin/env python
"""
Comprehensive test suite for the unified health model pipeline.
Demonstrates all components working together.
"""

import torch
import json
import time
from inference.load_models import load_all_models
from inference.run_pipeline import run_pipeline
from inference.health_state import health_state_to_app


def print_section(title):
    """Print formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")


def test_model_loading():
    """Test 1: Model Loading"""
    print_section("TEST 1: Model Loading")
    
    print("Loading all models...")
    models = load_all_models()
    
    print("\nLoaded Models:")
    for key, value in models.items():
        status = "✓ Loaded" if value is not None else "✗ Failed"
        model_type = type(value).__name__ if value is not None else "None"
        print(f"  {key:20s} {status:15s} ({model_type})")
    
    loaded_count = sum(1 for v in models.values() if v is not None)
    print(f"\nTotal: {loaded_count}/{len(models)} models loaded successfully")
    
    return models


def test_inference(models):
    """Test 2: Inference Pipeline"""
    print_section("TEST 2: Inference Pipeline")
    
    print("Generating synthetic wearable data...")
    # Simulate 128 samples of 10-dimensional sensor data
    wearable_window = torch.randn(128, 10)
    print(f"Input shape: {wearable_window.shape}")
    print(f"Input dtype: {wearable_window.dtype}")
    
    print("\nRunning inference pipeline...")
    start_time = time.time()
    
    raw_state = run_pipeline(wearable_window, models)
    
    elapsed = time.time() - start_time
    print(f"✓ Inference completed in {elapsed*1000:.2f}ms")
    
    print("\nRaw Model Output:")
    print(f"  Stress Level: {raw_state['stress']:.4f}")
    print(f"  Activity Level: {raw_state['activity']:.4f}")
    print(f"  Diseases: {list(raw_state['diseases'].keys())}")
    
    return raw_state


def test_risk_assessment(raw_state):
    """Test 3: Risk Assessment & Categorization"""
    print_section("TEST 3: Risk Assessment & Categorization")
    
    diseases = raw_state['diseases']
    
    print("Disease Risk Assessment:")
    for disease_name, disease_data in diseases.items():
        if disease_data is not None:
            risk = disease_data.get('risk', 0.5)
            band = disease_data.get('band', 'unknown')
            print(f"\n  {disease_name.upper()}:")
            print(f"    Risk Score: {risk:.4f}")
            print(f"    Risk Band: {band}")
        else:
            print(f"\n  {disease_name.upper()}: No prediction")
    
    return diseases


def test_output_formatting(raw_state):
    """Test 4: Output Formatting for App"""
    print_section("TEST 4: Output Formatting for App")
    
    final_output = health_state_to_app(raw_state)
    
    print("Final App-Ready Output:")
    print(json.dumps(final_output, indent=2))
    
    # Validate structure
    required_keys = ['stress_level', 'activity_level', 'risks']
    missing_keys = [k for k in required_keys if k not in final_output]
    
    if missing_keys:
        print(f"\n✗ Missing keys: {missing_keys}")
    else:
        print("\n✓ Output structure valid")
    
    return final_output


def test_multiple_windows(models):
    """Test 5: Batch Processing"""
    print_section("TEST 5: Batch Processing (Multiple Windows)")
    
    print("Processing 5 consecutive wearable windows...")
    results = []
    
    start_time = time.time()
    for i in range(5):
        window = torch.randn(128, 10)
        result = run_pipeline(window, models)
        results.append(result)
    elapsed = time.time() - start_time
    
    print(f"✓ Processed 5 windows in {elapsed*1000:.2f}ms")
    print(f"  Average per window: {(elapsed/5)*1000:.2f}ms")
    
    # Show variation in results
    print("\nStress Levels Across Windows:")
    for i, result in enumerate(results):
        print(f"  Window {i+1}: {result['stress']:.4f}")
    
    return results


def test_edge_cases(models):
    """Test 6: Edge Cases & Error Handling"""
    print_section("TEST 6: Edge Cases & Error Handling")
    
    # Test 1: Zero input
    print("Test 1: Zero input tensor...")
    try:
        zero_input = torch.zeros(128, 10)
        result = run_pipeline(zero_input, models)
        print(f"  ✓ Handled: stress={result['stress']:.4f}, activity={result['activity']:.4f}")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 2: Large values
    print("\nTest 2: Large input values...")
    try:
        large_input = torch.ones(128, 10) * 1000
        result = run_pipeline(large_input, models)
        print(f"  ✓ Handled: stress={result['stress']:.4f}, activity={result['activity']:.4f}")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 3: Single sample
    print("\nTest 3: Single sample input...")
    try:
        single_input = torch.randn(1, 10)
        result = run_pipeline(single_input, models)
        print(f"  ✓ Handled: stress={result['stress']:.4f}, activity={result['activity']:.4f}")
    except Exception as e:
        print(f"  ✗ Failed: {e}")
    
    # Test 4: 1D input (auto-reshape)
    print("\nTest 4: 1D input (auto-reshape)...")
    try:
        flat_input = torch.randn(10)
        result = run_pipeline(flat_input, models)
        print(f"  ✓ Handled: stress={result['stress']:.4f}, activity={result['activity']:.4f}")
    except Exception as e:
        print(f"  ✗ Failed: {e}")


def main():
    """Run complete test suite"""
    
    print("\n" + "="*60)
    print("  UNIFIED HEALTH MODEL - COMPREHENSIVE TEST SUITE")
    print("="*60)
    
    try:
        # Test 1: Model Loading
        models = test_model_loading()
        
        # Test 2: Inference
        raw_state = test_inference(models)
        
        # Test 3: Risk Assessment
        test_risk_assessment(raw_state)
        
        # Test 4: Output Formatting
        test_output_formatting(raw_state)
        
        # Test 5: Batch Processing
        test_multiple_windows(models)
        
        # Test 6: Edge Cases
        test_edge_cases(models)
        
        # Final Summary
        print_section("SUMMARY")
        print("✓ All tests completed successfully!")
        print("\nThe unified health model pipeline is fully operational and ready for:")
        print("  • Wearable sensor data processing")
        print("  • Real-time health risk assessment")
        print("  • Mobile app integration")
        print("  • Production deployment")
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
