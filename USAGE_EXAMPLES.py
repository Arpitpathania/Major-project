#!/usr/bin/env python3
"""
USAGE EXAMPLES - Copy and paste ready

Complete Health Assessment System - Practical Examples
"""

# ==============================================================================
# EXAMPLE 1: Simplest Possible Usage
# ==============================================================================

def example_1_basic():
    """Load models and get all 5 scores"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    
    # Load all models
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    
    # Create assessor
    assessor = CompleteHealthAssessment(models)
    
    # Generate or load your wearable data
    # Expected: 128 samples × 10 features
    wearable_data = torch.randn(128, 10)
    
    # Get complete assessment
    assessment = assessor.predict(wearable_data)
    
    # Extract the 5 scores
    stress_score = assessment['signal_scores']['stress']['score']
    activity_score = assessment['signal_scores']['activity']['score']
    htn_risk = assessment['disease_risks']['htn']['risk_score']
    cvd_risk = assessment['disease_risks']['cvd']['risk_score']
    t2d_risk = assessment['disease_risks']['t2d']['risk_score']
    
    # Print results
    print(f"""
    === COMPLETE HEALTH SCORES ===
    Stress Score:    {stress_score:.4f}
    Activity Score:  {activity_score:.4f}
    HTN Risk:        {htn_risk:.4f}
    CVD Risk:        {cvd_risk:.4f}
    T2D Risk:        {t2d_risk:.4f}
    """)
    
    return assessment


# ==============================================================================
# EXAMPLE 2: Load Data from CSV and Predict
# ==============================================================================

def example_2_from_csv():
    """Load sensor data from CSV file"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import pandas as pd
    import torch
    
    # Load CSV (expected: 128 rows, 10 columns)
    data = pd.read_csv('wearable_data.csv')
    
    # Convert to tensor
    wearable_data = torch.tensor(data.values, dtype=torch.float32)
    
    # Load models
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    # Predict
    assessment = assessor.predict(wearable_data)
    
    print(f"Assessment complete at {assessment['timestamp']}")
    print(f"Overall status: {assessment['overall_health_status']['status']}")


# ==============================================================================
# EXAMPLE 3: Get Risk Classifications (Not Just Numbers)
# ==============================================================================

def example_3_risk_classifications():
    """Get risk bands and recommendations"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    wearable_data = torch.randn(128, 10)
    assessment = assessor.predict(wearable_data)
    
    # Get detailed disease info
    for disease in ['htn', 'cvd', 't2d']:
        disease_data = assessment['disease_risks'][disease]
        print(f"""
        {disease.upper()}:
          Risk Score:    {disease_data['risk_score']:.4f}
          Risk Band:     {disease_data['risk_band'].upper()}
          Confidence:    {disease_data['confidence']:.0%}
          Recommendation: {disease_data['recommendation']}
        """)


# ==============================================================================
# EXAMPLE 4: Beautiful Formatted Report
# ==============================================================================

def example_4_formatted_report():
    """Print a beautiful formatted report"""
    from complete_inference import (EnhancedModelLoader, CompleteHealthAssessment, 
                                     HealthReportFormatter)
    import torch
    
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    wearable_data = torch.randn(128, 10)
    assessment = assessor.predict(wearable_data)
    
    # Print beautiful report to console
    HealthReportFormatter.print_report(assessment)
    
    # Get JSON for storing in database
    json_output = HealthReportFormatter.to_json(assessment)
    print("\nJSON Output:")
    print(json_output)


# ==============================================================================
# EXAMPLE 5: Process Multiple Patients
# ==============================================================================

def example_5_batch_processing():
    """Process multiple patients in sequence"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    import json
    
    # Load models ONCE (reuse for all patients)
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    # Sample patient data
    patients = [
        {'id': 'P001', 'age': 45},
        {'id': 'P002', 'age': 55},
        {'id': 'P003', 'age': 65},
    ]
    
    results = []
    
    for patient in patients:
        # Load or generate patient's wearable data
        wearable_data = torch.randn(128, 10)
        
        # Get assessment
        assessment = assessor.predict(wearable_data)
        
        # Extract key scores
        result = {
            'patient_id': patient['id'],
            'age': patient['age'],
            'timestamp': assessment['timestamp'],
            'scores': {
                'stress': assessment['signal_scores']['stress']['score'],
                'activity': assessment['signal_scores']['activity']['score'],
                'htn_risk': assessment['disease_risks']['htn']['risk_score'],
                'cvd_risk': assessment['disease_risks']['cvd']['risk_score'],
                't2d_risk': assessment['disease_risks']['t2d']['risk_score'],
            },
            'risk_bands': {
                'htn': assessment['disease_risks']['htn']['risk_band'],
                'cvd': assessment['disease_risks']['cvd']['risk_band'],
                't2d': assessment['disease_risks']['t2d']['risk_band'],
            }
        }
        
        results.append(result)
        print(f"✓ Processed {patient['id']}")
    
    # Save results
    with open('batch_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Processed {len(results)} patients")
    print(f"✓ Results saved to batch_results.json")
    
    return results


# ==============================================================================
# EXAMPLE 6: Access All Assessment Details
# ==============================================================================

def example_6_detailed_access():
    """Access every field in the assessment"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    wearable_data = torch.randn(128, 10)
    assessment = assessor.predict(wearable_data)
    
    # Timestamp
    timestamp = assessment['timestamp']
    
    # Signal Scores
    stress_score = assessment['signal_scores']['stress']['score']
    stress_level = assessment['signal_scores']['stress']['level']
    stress_interpretation = assessment['signal_scores']['stress']['interpretation']
    
    activity_score = assessment['signal_scores']['activity']['score']
    activity_level = assessment['signal_scores']['activity']['level']
    activity_interpretation = assessment['signal_scores']['activity']['interpretation']
    
    # HTN Details
    htn_risk_score = assessment['disease_risks']['htn']['risk_score']
    htn_raw_score = assessment['disease_risks']['htn']['raw_score']
    htn_confidence = assessment['disease_risks']['htn']['confidence']
    htn_risk_band = assessment['disease_risks']['htn']['risk_band']
    htn_recommendation = assessment['disease_risks']['htn']['recommendation']
    htn_status = assessment['disease_risks']['htn']['status']
    
    # CVD Details
    cvd_risk_score = assessment['disease_risks']['cvd']['risk_score']
    cvd_confidence = assessment['disease_risks']['cvd']['confidence']
    
    # T2D Details
    t2d_risk_score = assessment['disease_risks']['t2d']['risk_score']
    t2d_confidence = assessment['disease_risks']['t2d']['confidence']
    
    # Overall Status
    overall_status = assessment['overall_health_status']['status']
    overall_action = assessment['overall_health_status']['action']
    risk_count = assessment['overall_health_status']['risk_count']
    
    print(f"""
    TIMESTAMP: {timestamp}
    
    STRESS:
      Score: {stress_score:.4f}
      Level: {stress_level}
      Interpretation: {stress_interpretation}
    
    ACTIVITY:
      Score: {activity_score:.4f}
      Level: {activity_level}
      Interpretation: {activity_interpretation}
    
    HTN RISK:
      Score: {htn_risk_score:.4f}
      Raw: {htn_raw_score:.4f}
      Confidence: {htn_confidence:.0%}
      Band: {htn_risk_band}
      Recommendation: {htn_recommendation}
      Status: {htn_status}
    
    CVD RISK:
      Score: {cvd_risk_score:.4f}
      Confidence: {cvd_confidence:.0%}
    
    T2D RISK:
      Score: {t2d_risk_score:.4f}
      Confidence: {t2d_confidence:.0%}
    
    OVERALL:
      Status: {overall_status}
      Action: {overall_action}
      Risk Count: {risk_count}
    """)


# ==============================================================================
# EXAMPLE 7: Export Results to Database
# ==============================================================================

def example_7_database_export():
    """Save assessment results to SQLite database"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    import sqlite3
    import json
    
    # Create database
    conn = sqlite3.connect('health_assessments.db')
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY,
            patient_id TEXT,
            timestamp TEXT,
            stress_score REAL,
            activity_score REAL,
            htn_risk REAL,
            cvd_risk REAL,
            t2d_risk REAL,
            assessment_json TEXT
        )
    ''')
    
    # Load models
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    # Process patient
    patient_id = 'P001'
    wearable_data = torch.randn(128, 10)
    assessment = assessor.predict(wearable_data)
    
    # Insert into database
    cursor.execute('''
        INSERT INTO assessments 
        (patient_id, timestamp, stress_score, activity_score, htn_risk, cvd_risk, t2d_risk, assessment_json)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        patient_id,
        assessment['timestamp'],
        assessment['signal_scores']['stress']['score'],
        assessment['signal_scores']['activity']['score'],
        assessment['disease_risks']['htn']['risk_score'],
        assessment['disease_risks']['cvd']['risk_score'],
        assessment['disease_risks']['t2d']['risk_score'],
        json.dumps(assessment)
    ))
    
    conn.commit()
    print(f"✓ Assessment saved for {patient_id}")


# ==============================================================================
# EXAMPLE 8: Error Handling
# ==============================================================================

def example_8_error_handling():
    """Handle errors gracefully"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    
    try:
        # Load models
        loader = EnhancedModelLoader()
        models = loader.load_all_models()
        assessor = CompleteHealthAssessment(models)
        
        # Try to process data
        wearable_data = torch.randn(128, 10)
        assessment = assessor.predict(wearable_data)
        
        # Check for errors
        for disease in ['htn', 'cvd', 't2d']:
            if assessment['disease_risks'][disease]['status'] != 'success':
                print(f"⚠️ {disease.upper()} prediction had issues")
        
        # Print report
        print("✓ Assessment completed")
        print(f"Overall status: {assessment['overall_health_status']['status']}")
        
    except FileNotFoundError as e:
        print(f"❌ Model file not found: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


# ==============================================================================
# EXAMPLE 9: Real-time Monitoring Loop
# ==============================================================================

def example_9_monitoring_loop():
    """Continuous monitoring with periodic assessments"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    import time
    
    # Load models once
    print("Loading models...")
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    # Simulate continuous monitoring
    print("\nStarting continuous monitoring (press Ctrl+C to stop)...")
    iteration = 0
    
    try:
        while True:
            iteration += 1
            
            # Simulate receiving new wearable data
            wearable_data = torch.randn(128, 10)
            
            # Get assessment
            assessment = assessor.predict(wearable_data)
            
            # Print summary
            stress = assessment['signal_scores']['stress']['score']
            activity = assessment['signal_scores']['activity']['score']
            htn = assessment['disease_risks']['htn']['risk_score']
            cvd = assessment['disease_risks']['cvd']['risk_score']
            t2d = assessment['disease_risks']['t2d']['risk_score']
            
            print(f"\nIteration {iteration}: Stress={stress:.2f}, Activity={activity:.2f}, " +
                  f"HTN={htn:.2f}, CVD={cvd:.2f}, T2D={t2d:.2f}")
            
            # Check for high-risk conditions
            if htn > 0.7 or cvd > 0.7 or t2d > 0.7:
                print("  ⚠️ HIGH RISK CONDITION DETECTED!")
            
            # Wait before next assessment (e.g., every 5 seconds)
            time.sleep(5)
    
    except KeyboardInterrupt:
        print(f"\n✓ Monitoring stopped after {iteration} iterations")


# ==============================================================================
# EXAMPLE 10: Compare Two Assessments
# ==============================================================================

def example_10_comparison():
    """Compare assessment before and after intervention"""
    from complete_inference import EnhancedModelLoader, CompleteHealthAssessment
    import torch
    
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    assessor = CompleteHealthAssessment(models)
    
    # Baseline assessment
    print("=== BASELINE ASSESSMENT ===")
    baseline_data = torch.randn(128, 10)
    baseline = assessor.predict(baseline_data)
    
    print(f"Stress:      {baseline['signal_scores']['stress']['score']:.4f}")
    print(f"Activity:    {baseline['signal_scores']['activity']['score']:.4f}")
    print(f"HTN Risk:    {baseline['disease_risks']['htn']['risk_score']:.4f}")
    print(f"CVD Risk:    {baseline['disease_risks']['cvd']['risk_score']:.4f}")
    print(f"T2D Risk:    {baseline['disease_risks']['t2d']['risk_score']:.4f}")
    
    # After intervention assessment
    print("\n=== AFTER INTERVENTION ASSESSMENT ===")
    followup_data = torch.randn(128, 10)
    followup = assessor.predict(followup_data)
    
    print(f"Stress:      {followup['signal_scores']['stress']['score']:.4f}")
    print(f"Activity:    {followup['signal_scores']['activity']['score']:.4f}")
    print(f"HTN Risk:    {followup['disease_risks']['htn']['risk_score']:.4f}")
    print(f"CVD Risk:    {followup['disease_risks']['cvd']['risk_score']:.4f}")
    print(f"T2D Risk:    {followup['disease_risks']['t2d']['risk_score']:.4f}")
    
    # Calculate changes
    print("\n=== CHANGES ===")
    print(f"Stress:      {followup['signal_scores']['stress']['score'] - baseline['signal_scores']['stress']['score']:+.4f}")
    print(f"Activity:    {followup['signal_scores']['activity']['score'] - baseline['signal_scores']['activity']['score']:+.4f}")
    print(f"HTN Risk:    {followup['disease_risks']['htn']['risk_score'] - baseline['disease_risks']['htn']['risk_score']:+.4f}")
    print(f"CVD Risk:    {followup['disease_risks']['cvd']['risk_score'] - baseline['disease_risks']['cvd']['risk_score']:+.4f}")
    print(f"T2D Risk:    {followup['disease_risks']['t2d']['risk_score'] - baseline['disease_risks']['t2d']['risk_score']:+.4f}")


# ==============================================================================
# RUN EXAMPLES
# ==============================================================================

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║         COMPLETE HEALTH ASSESSMENT - USAGE EXAMPLES        ║
    ║                                                            ║
    ║  Copy and paste any example to your Python script         ║
    ╚════════════════════════════════════════════════════════════╝
    
    Available examples:
    
    1. example_1_basic()              - Simplest usage
    2. example_2_from_csv()           - Load from CSV
    3. example_3_risk_classifications() - Get risk bands
    4. example_4_formatted_report()   - Beautiful report
    5. example_5_batch_processing()   - Process multiple patients
    6. example_6_detailed_access()    - Access all fields
    7. example_7_database_export()    - Save to database
    8. example_8_error_handling()     - Error handling
    9. example_9_monitoring_loop()    - Continuous monitoring
    10. example_10_comparison()        - Before/after comparison
    
    To run: Uncomment the example you want and run this file
    """)
    
    # Uncomment the example you want to run:
    # example_1_basic()
    # example_2_from_csv()
    # example_3_risk_classifications()
    # example_4_formatted_report()
    # example_5_batch_processing()
    # example_6_detailed_access()
    # example_7_database_export()
    # example_8_error_handling()
    # example_9_monitoring_loop()
    # example_10_comparison()
