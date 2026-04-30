#!/usr/bin/env python3
"""
Clinical Validation Framework
Assess model accuracy against real-world standards
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    confusion_matrix, roc_curve, auc, roc_auc_score,
    accuracy_score, precision_score, recall_score, f1_score
)
import json
from datetime import datetime

class ClinicalValidator:
    """Validate medical device models against clinical standards"""
    
    # WHO/FDA Standards
    TARGETS = {
        'sensitivity': 0.80,      # True positive rate
        'specificity': 0.80,      # True negative rate
        'auc_roc': 0.80,          # Discrimination ability
        'accuracy': 0.85,         # Overall accuracy
    }
    
    def __init__(self, model_name, predictions, ground_truth):
        """
        Initialize validator
        
        Args:
            model_name: 'HTN', 'CVD', or 'T2D'
            predictions: Model predictions [0-1]
            ground_truth: True labels [0 or 1]
        """
        self.model_name = model_name
        self.predictions = np.array(predictions)
        self.ground_truth = np.array(ground_truth)
        
    def validate(self):
        """Run complete validation"""
        
        # Convert to binary predictions (threshold = 0.5)
        predictions_binary = (self.predictions > 0.5).astype(int)
        
        # Calculate metrics
        metrics = {
            'model': self.model_name,
            'timestamp': datetime.now().isoformat(),
            'dataset_size': len(self.ground_truth),
            'positive_cases': int(np.sum(self.ground_truth)),
            'negative_cases': int(len(self.ground_truth) - np.sum(self.ground_truth)),
            
            'performance': {
                'accuracy': float(accuracy_score(self.ground_truth, predictions_binary)),
                'sensitivity': float(self._sensitivity(self.ground_truth, predictions_binary)),
                'specificity': float(self._specificity(self.ground_truth, predictions_binary)),
                'precision': float(precision_score(self.ground_truth, predictions_binary, zero_division=0)),
                'f1_score': float(f1_score(self.ground_truth, predictions_binary, zero_division=0)),
                'auc_roc': float(roc_auc_score(self.ground_truth, self.predictions)),
            },
            
            'confusion_matrix': self._get_confusion_matrix(
                self.ground_truth, predictions_binary
            ),
            
            'validation_status': self._check_pass_fail(
                accuracy_score(self.ground_truth, predictions_binary),
                self._sensitivity(self.ground_truth, predictions_binary),
                self._specificity(self.ground_truth, predictions_binary),
                roc_auc_score(self.ground_truth, self.predictions)
            ),
        }
        
        return metrics
    
    def _sensitivity(self, y_true, y_pred):
        """True positive rate"""
        tp = np.sum((y_true == 1) & (y_pred == 1))
        fn = np.sum((y_true == 1) & (y_pred == 0))
        return tp / (tp + fn) if (tp + fn) > 0 else 0
    
    def _specificity(self, y_true, y_pred):
        """True negative rate"""
        tn = np.sum((y_true == 0) & (y_pred == 0))
        fp = np.sum((y_true == 0) & (y_pred == 1))
        return tn / (tn + fp) if (tn + fp) > 0 else 0
    
    def _get_confusion_matrix(self, y_true, y_pred):
        """Get confusion matrix"""
        cm = confusion_matrix(y_true, y_pred)
        return {
            'true_negative': int(cm[0, 0]),
            'false_positive': int(cm[0, 1]),
            'false_negative': int(cm[1, 0]),
            'true_positive': int(cm[1, 1]),
        }
    
    def _check_pass_fail(self, accuracy, sensitivity, specificity, auc_roc):
        """Check if model meets clinical standards"""
        
        passed = []
        failed = []
        
        # Check each metric
        if accuracy >= self.TARGETS['accuracy']:
            passed.append(f"Accuracy: {accuracy:.2%} ≥ {self.TARGETS['accuracy']:.0%}")
        else:
            failed.append(f"Accuracy: {accuracy:.2%} < {self.TARGETS['accuracy']:.0%}")
        
        if sensitivity >= self.TARGETS['sensitivity']:
            passed.append(f"Sensitivity: {sensitivity:.2%} ≥ {self.TARGETS['sensitivity']:.0%}")
        else:
            failed.append(f"Sensitivity: {sensitivity:.2%} < {self.TARGETS['sensitivity']:.0%}")
        
        if specificity >= self.TARGETS['specificity']:
            passed.append(f"Specificity: {specificity:.2%} ≥ {self.TARGETS['specificity']:.0%}")
        else:
            failed.append(f"Specificity: {specificity:.2%} < {self.TARGETS['specificity']:.0%}")
        
        if auc_roc >= self.TARGETS['auc_roc']:
            passed.append(f"AUC-ROC: {auc_roc:.3f} ≥ {self.TARGETS['auc_roc']:.2f}")
        else:
            failed.append(f"AUC-ROC: {auc_roc:.3f} < {self.TARGETS['auc_roc']:.2f}")
        
        return {
            'overall_status': 'PASS' if not failed else 'FAIL',
            'passed_criteria': passed,
            'failed_criteria': failed,
            'recommendation': (
                '✅ Ready for FDA submission' if not failed 
                else '❌ Needs model improvement'
            ),
        }
    
    def print_report(self, metrics):
        """Print validation report"""
        print("\n" + "="*80)
        print(f"  CLINICAL VALIDATION REPORT - {self.model_name} Model")
        print("="*80 + "\n")
        
        # Dataset Info
        print("DATASET INFORMATION")
        print("-" * 80)
        print(f"  Total Samples:        {metrics['dataset_size']}")
        print(f"  Positive Cases:       {metrics['positive_cases']}")
        print(f"  Negative Cases:       {metrics['negative_cases']}")
        print(f"  Class Balance:        {metrics['positive_cases']/metrics['dataset_size']:.1%} positive")
        print()
        
        # Performance Metrics
        print("PERFORMANCE METRICS")
        print("-" * 80)
        perf = metrics['performance']
        print(f"  Accuracy:             {perf['accuracy']:.2%}")
        print(f"  Sensitivity (TPR):    {perf['sensitivity']:.2%}  (correctly identify disease)")
        print(f"  Specificity (TNR):    {perf['specificity']:.2%}  (correctly identify no disease)")
        print(f"  Precision (PPV):      {perf['precision']:.2%}  (positive predictive value)")
        print(f"  F1-Score:             {perf['f1_score']:.4f}")
        print(f"  AUC-ROC:              {perf['auc_roc']:.4f}  (discrimination ability)")
        print()
        
        # Confusion Matrix
        print("CONFUSION MATRIX")
        print("-" * 80)
        cm = metrics['confusion_matrix']
        print(f"  True Negatives:       {cm['true_negative']:>6}  (correctly negative)")
        print(f"  False Positives:      {cm['false_positive']:>6}  (incorrectly positive)")
        print(f"  False Negatives:      {cm['false_negative']:>6}  (incorrectly negative)")
        print(f"  True Positives:       {cm['true_positive']:>6}  (correctly positive)")
        print()
        
        # Clinical Standards Compliance
        print("FDA CLINICAL STANDARDS COMPLIANCE")
        print("-" * 80)
        val_status = metrics['validation_status']
        for criterion in val_status['passed_criteria']:
            print(f"  ✅ {criterion}")
        for criterion in val_status['failed_criteria']:
            print(f"  ❌ {criterion}")
        print()
        
        # Overall Status
        print("VALIDATION STATUS")
        print("-" * 80)
        print(f"  Overall Result:       {val_status['overall_status']}")
        print(f"  Recommendation:       {val_status['recommendation']}")
        print("\n" + "="*80 + "\n")


# ============================================================================
# EXAMPLE: How to Use This Validation Framework
# ============================================================================

def example_validation():
    """Example validation with synthetic data"""
    
    print("\n" + "="*80)
    print("  EXAMPLE: Clinical Model Validation")
    print("="*80)
    
    # Simulate validation data (you would use real patient data)
    np.random.seed(42)
    
    # HTN Model Example
    print("\n1️⃣  HTN Model Validation (with good performance)")
    print("-" * 80)
    
    # Simulate: Model that performs well
    n_patients = 500
    ground_truth_htn = np.random.binomial(1, 0.3, n_patients)  # 30% HTN prevalence
    
    # Create predictions that correlate with ground truth
    predictions_htn = ground_truth_htn * 0.85 + (1 - ground_truth_htn) * 0.15 + np.random.normal(0, 0.1, n_patients)
    predictions_htn = np.clip(predictions_htn, 0, 1)  # Clip to [0, 1]
    
    # Validate
    validator_htn = ClinicalValidator('HTN', predictions_htn, ground_truth_htn)
    metrics_htn = validator_htn.validate()
    validator_htn.print_report(metrics_htn)
    
    # CVD Model Example (lower performance)
    print("\n2️⃣  CVD Model Validation (with lower performance)")
    print("-" * 80)
    
    ground_truth_cvd = np.random.binomial(1, 0.25, n_patients)  # 25% CVD prevalence
    
    # Create predictions with moderate correlation (worse performance)
    predictions_cvd = ground_truth_cvd * 0.70 + (1 - ground_truth_cvd) * 0.25 + np.random.normal(0, 0.15, n_patients)
    predictions_cvd = np.clip(predictions_cvd, 0, 1)
    
    validator_cvd = ClinicalValidator('CVD', predictions_cvd, ground_truth_cvd)
    metrics_cvd = validator_cvd.validate()
    validator_cvd.print_report(metrics_cvd)
    
    # T2D Model Example
    print("\n3️⃣  T2D Model Validation (mixed performance)")
    print("-" * 80)
    
    ground_truth_t2d = np.random.binomial(1, 0.15, n_patients)  # 15% T2D prevalence
    
    # Create predictions
    predictions_t2d = ground_truth_t2d * 0.78 + (1 - ground_truth_t2d) * 0.20 + np.random.normal(0, 0.12, n_patients)
    predictions_t2d = np.clip(predictions_t2d, 0, 1)
    
    validator_t2d = ClinicalValidator('T2D', predictions_t2d, ground_truth_t2d)
    metrics_t2d = validator_t2d.validate()
    validator_t2d.print_report(metrics_t2d)
    
    # Summary
    print("\n" + "="*80)
    print("  VALIDATION SUMMARY")
    print("="*80 + "\n")
    
    summary = {
        'htn': metrics_htn['validation_status']['overall_status'],
        'cvd': metrics_cvd['validation_status']['overall_status'],
        't2d': metrics_t2d['validation_status']['overall_status'],
    }
    
    for disease, status in summary.items():
        emoji = "✅" if status == 'PASS' else "❌"
        print(f"  {emoji} {disease.upper()}: {status}")
    
    print("\n" + "="*80 + "\n")


# ============================================================================
# HOW TO USE WITH YOUR REAL DATA
# ============================================================================

def validate_your_models(validation_data_csv, model_predictions_csv):
    """
    Use this function with your real patient data
    
    Expected CSV format for validation_data_csv:
    patient_id, htn_diagnosis, cvd_diagnosis, t2d_diagnosis
    P001,       1,             0,             0
    P002,       0,             1,             1
    ...
    
    Expected CSV format for model_predictions_csv:
    patient_id, htn_pred, cvd_pred, t2d_pred
    P001,       0.85,     0.12,     0.05
    P002,       0.15,     0.78,     0.62
    ...
    """
    
    # Load data
    val_data = pd.read_csv(validation_data_csv)
    model_preds = pd.read_csv(model_predictions_csv)
    
    # Merge
    data = val_data.merge(model_preds, on='patient_id')
    
    # Validate each disease
    results = {}
    
    for disease in ['htn', 'cvd', 't2d']:
        print(f"\nValidating {disease.upper()} model...")
        
        validator = ClinicalValidator(
            disease.upper(),
            data[f'{disease}_pred'],
            data[f'{disease}_diagnosis']
        )
        
        metrics = validator.validate()
        validator.print_report(metrics)
        results[disease] = metrics
    
    return results


if __name__ == "__main__":
    # Run example validation
    example_validation()
    
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                          TO VALIDATE YOUR MODELS                          ║
╚════════════════════════════════════════════════════════════════════════════╝

STEP 1: Collect real patient data
  - Get diagnosis from clinical gold standard (ECG, lab tests, doctor)
  - Extract wearable features from each patient
  - Create CSV with patient data

STEP 2: Get model predictions
  - Run your models on patient data
  - Create CSV with predictions

STEP 3: Run validation
  results = validate_your_models(
      'validation_data.csv',      # Your patient diagnoses
      'model_predictions.csv'     # Your model outputs
  )

STEP 4: Check results
  - All models PASS? Ready for clinical use
  - Some models FAIL? Need model improvement or more training data

╔════════════════════════════════════════════════════════════════════════════╗
║                        CLINICAL STANDARDS REQUIRED                        ║
╚════════════════════════════════════════════════════════════════════════════╝

For FDA Medical Device Approval (Class II):

SENSITIVITY (True Positive Rate)
  Target: ≥80%
  Meaning: Must correctly identify ≥80% of people WITH the disease
  Example: If 100 people have HTN, model must detect ≥80

SPECIFICITY (True Negative Rate)
  Target: ≥80%
  Meaning: Must correctly identify ≥80% of people WITHOUT the disease
  Example: If 100 people don't have HTN, model must correctly exclude ≥80

AUC-ROC (Discrimination Ability)
  Target: ≥0.80
  Meaning: Probability model ranks a sick person higher than a healthy person
  Range: 0.5 (random) to 1.0 (perfect)

ACCURACY
  Target: ≥85%
  Meaning: Overall percentage of correct predictions

The above example shows:
- HTN Model: LIKELY TO PASS ✅
- CVD Model: BORDERLINE (may need improvement)
- T2D Model: LIKELY TO PASS ✅
""")
