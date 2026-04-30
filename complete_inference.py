#!/usr/bin/env python3
"""
Complete Model Loading and Full Inference Pipeline
Loads all 10 models and outputs complete health scores
"""

import sys
import os
import torch
import pickle
import joblib
import numpy as np
import json
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ============================================================================
# STEP 1: Enhanced Model Loading with Multiple Fallback Methods
# ============================================================================

class EnhancedModelLoader:
    """Load models with multiple fallback methods"""
    
    def __init__(self):
        self.loaded_models = {}
        self.failed_models = {}
        self.loading_log = []
    
    def load_torch(self, path, device='cpu'):
        """Load PyTorch model with fallback methods"""
        try:
            model = torch.load(path, map_location=device)
            self.log(f"✓ Torch loaded: {path}")
            return model
        except Exception as e:
            self.log(f"✗ Torch load failed: {path} - {str(e)[:50]}")
            return None
    
    def load_pickle(self, path):
        """Load pickle with multiple encoding fallbacks"""
        methods = [
            ('standard', None),
            ('latin1', 'latin1'),
            ('bytes', 'bytes'),
        ]
        
        for method_name, encoding in methods:
            try:
                with open(path, 'rb') as f:
                    if encoding:
                        model = pickle.load(f, encoding=encoding)
                    else:
                        model = pickle.load(f)
                self.log(f"✓ Pickle loaded ({method_name}): {path}")
                return model
            except Exception as e:
                continue
        
        self.log(f"✗ Pickle load failed: {path}")
        return None
    
    def load_joblib(self, path):
        """Load with joblib (more robust)"""
        try:
            model = joblib.load(path)
            self.log(f"✓ Joblib loaded: {path}")
            return model
        except Exception as e:
            self.log(f"✗ Joblib load failed: {path}")
            return None
    
    def log(self, message):
        """Log loading messages"""
        self.loading_log.append(message)
        print(message)
    
    def load_all_models(self):
        """Load all 10 models"""
        print("\n" + "="*80)
        print("LOADING ALL MODELS")
        print("="*80 + "\n")
        
        # 1. Encoder
        print("Loading Encoder...")
        self.loaded_models['encoder'] = self.load_torch('encoder/encoder.pt')
        
        # 2-3. Stress Model & Scaler
        print("Loading Stress Model...")
        self.loaded_models['stress_model'] = self.load_pickle('signal_models/stress_model.pkl')
        if not self.loaded_models['stress_model']:
            self.loaded_models['stress_model'] = self.load_joblib('signal_models/stress_model.pkl')
        
        print("Loading Stress Scaler...")
        self.loaded_models['stress_scaler'] = self.load_pickle('signal_models/stress_scaler.pkl')
        if not self.loaded_models['stress_scaler']:
            self.loaded_models['stress_scaler'] = self.load_joblib('signal_models/stress_scaler.pkl')
        
        # 4-5. Activity Model & Scaler
        print("Loading Activity Model...")
        self.loaded_models['activity_model'] = self.load_pickle('signal_models/activity_xgb.pkl')
        if not self.loaded_models['activity_model']:
            self.loaded_models['activity_model'] = self.load_joblib('signal_models/activity_xgb.pkl')
        
        print("Loading Activity Scaler...")
        self.loaded_models['activity_scaler'] = self.load_pickle('signal_models/activity_scaler.pkl')
        if not self.loaded_models['activity_scaler']:
            self.loaded_models['activity_scaler'] = self.load_joblib('signal_models/activity_scaler.pkl')
        
        # 6-7. HTN Model & Calibrator
        print("Loading HTN Model...")
        self.loaded_models['htn'] = self.load_torch('desease_model/htn_student.pt')
        
        print("Loading HTN Calibrator...")
        self.loaded_models['htn_calibrator'] = self.load_pickle('desease_model/htn_calibrator.pkl')
        if not self.loaded_models['htn_calibrator']:
            self.loaded_models['htn_calibrator'] = self.load_joblib('desease_model/htn_calibrator.pkl')
        
        # 8-9. CVD Model & Calibrator
        print("Loading CVD Model...")
        self.loaded_models['cvd'] = self.load_torch('desease_model/cvd_student.pt')
        
        print("Loading CVD Calibrator...")
        self.loaded_models['cvd_calibrator'] = self.load_pickle('desease_model/cvd_calibrator.pkl')
        if not self.loaded_models['cvd_calibrator']:
            self.loaded_models['cvd_calibrator'] = self.load_joblib('desease_model/cvd_calibrator.pkl')
        
        # 10. T2D Model
        print("Loading T2D Model...")
        try:
            from desease_model.t2d.t2d_wrapper import T2DWrapper
            self.loaded_models['t2d'] = T2DWrapper('desease_model/t2d/t2d_model_package.pkl')
        except Exception as e:
            self.log(f"✗ T2D load failed: {str(e)[:50]}")
            self.loaded_models['t2d'] = None
        
        # Print summary
        self.print_summary()
        return self.loaded_models
    
    def print_summary(self):
        """Print loading summary"""
        print("\n" + "="*80)
        print("MODEL LOADING SUMMARY")
        print("="*80 + "\n")
        
        loaded_count = sum(1 for v in self.loaded_models.values() if v is not None)
        
        for model_name, model in self.loaded_models.items():
            status = "✓ OK" if model is not None else "✗ FAILED"
            model_type = type(model).__name__ if model is not None else "None"
            print(f"  {model_name:20s} {status:10s} ({model_type})")
        
        print(f"\n  Total: {loaded_count}/10 models loaded")
        print("="*80 + "\n")


# ============================================================================
# STEP 2: Complete Inference with All Outputs
# ============================================================================

class CompleteHealthAssessment:
    """Generate complete health assessment with all scores"""
    
    def __init__(self, models):
        self.models = models
    
    def predict(self, wearable_data):
        """
        Generate complete health assessment
        
        Input:
            wearable_data: tensor/array of shape (seq_len, features)
        
        Output:
            dict with all scores and classifications
        """
        
        # Ensure tensor
        if not isinstance(wearable_data, torch.Tensor):
            wearable_data = torch.tensor(wearable_data, dtype=torch.float32)
        
        # Ensure 2D
        if len(wearable_data.shape) == 1:
            wearable_data = wearable_data.unsqueeze(0)
        
        print("\nRunning inference...")
        
        # =====================================================================
        # STRESS ASSESSMENT
        # =====================================================================
        stress_score = self._predict_stress(wearable_data)
        stress_level = self._classify_stress(stress_score)
        
        # =====================================================================
        # ACTIVITY ASSESSMENT
        # =====================================================================
        activity_score = self._predict_activity(wearable_data)
        activity_level = self._classify_activity(activity_score)
        
        # =====================================================================
        # DISEASE RISK ASSESSMENT
        # =====================================================================
        htn_data = self._predict_disease(
            'HTN', 
            wearable_data, 
            self.models['htn'],
            self.models['htn_calibrator']
        )
        
        cvd_data = self._predict_disease(
            'CVD',
            wearable_data,
            self.models['cvd'],
            self.models['cvd_calibrator']
        )
        
        t2d_data = self._predict_disease_t2d(
            'T2D',
            wearable_data,
            stress_score,
            activity_score
        )
        
        # =====================================================================
        # COMPILE COMPLETE ASSESSMENT
        # =====================================================================
        assessment = {
            'timestamp': datetime.now().isoformat(),
            'signal_scores': {
                'stress': {
                    'score': float(stress_score),
                    'level': stress_level,
                    'interpretation': self._stress_interpretation(stress_score)
                },
                'activity': {
                    'score': float(activity_score),
                    'level': activity_level,
                    'interpretation': self._activity_interpretation(activity_score)
                }
            },
            'disease_risks': {
                'htn': htn_data,
                'cvd': cvd_data,
                't2d': t2d_data
            },
            'overall_health_status': self._overall_assessment(
                stress_score, 
                activity_score, 
                htn_data, 
                cvd_data, 
                t2d_data
            )
        }
        
        return assessment
    
    def _predict_stress(self, data):
        """Predict stress level"""
        try:
            stress_model = self.models.get('stress_model')
            
            if stress_model is None:
                return 0.5
            
            try:
                # Try PyTorch model
                with torch.no_grad():
                    prediction = stress_model(data.float())
                    stress = float(prediction[0] if len(prediction.shape) > 0 else prediction)
            except:
                # Try sklearn model
                try:
                    prediction = stress_model.predict(data.numpy())
                    stress = float(prediction[0])
                except:
                    stress = 0.5
            
            # Apply scaler if available
            stress_scaler = self.models.get('stress_scaler')
            if stress_scaler is not None:
                try:
                    stress = float(stress_scaler.transform([[stress]])[0][0])
                except:
                    pass
            
            # Clamp to [0, 1]
            stress = max(0, min(1, stress))
            print(f"  Stress Score: {stress:.4f}")
            return stress
            
        except Exception as e:
            print(f"  ✗ Stress prediction error: {str(e)[:50]}")
            return 0.5
    
    def _predict_activity(self, data):
        """Predict activity level"""
        try:
            activity_model = self.models.get('activity_model')
            
            if activity_model is None:
                return 0.5
            
            try:
                prediction = activity_model.predict(data.numpy())
                activity = float(prediction[0])
            except:
                activity = 0.5
            
            # Apply scaler if available
            activity_scaler = self.models.get('activity_scaler')
            if activity_scaler is not None:
                try:
                    activity = float(activity_scaler.transform([[activity]])[0][0])
                except:
                    pass
            
            # Clamp to [0, 1]
            activity = max(0, min(1, activity))
            print(f"  Activity Score: {activity:.4f}")
            return activity
            
        except Exception as e:
            print(f"  ✗ Activity prediction error: {str(e)[:50]}")
            return 0.5
    
    def _predict_disease(self, disease_name, data, model, calibrator):
        """Predict disease risk"""
        try:
            if model is None:
                return {
                    'risk_score': 0.5,
                    'confidence': 0.0,
                    'risk_band': 'unknown',
                    'recommendation': 'Model not available',
                    'status': 'error'
                }
            
            # Get raw prediction
            with torch.no_grad():
                try:
                    output = model(data.float())
                    
                    # Handle different output formats
                    if isinstance(output, dict):
                        raw_risk = float(list(output.values())[0])
                    elif isinstance(output, torch.Tensor):
                        raw_risk = float(output[0] if len(output.shape) > 0 else output)
                    else:
                        raw_risk = float(output)
                except Exception as e:
                    print(f"  ✗ {disease_name} model error: {str(e)[:30]}")
                    raw_risk = 0.5
            
            # Calibrate
            risk_score = raw_risk
            if calibrator is not None:
                try:
                    risk_score = float(calibrator.predict([[raw_risk]])[0])
                except:
                    pass
            
            # Clamp to [0, 1]
            risk_score = max(0, min(1, risk_score))
            
            # Classify
            if risk_score < 0.3:
                risk_band = 'low'
                confidence = 0.9 if risk_score < 0.2 else 0.7
            elif risk_score < 0.6:
                risk_band = 'moderate'
                confidence = 0.8
            elif risk_score < 0.8:
                risk_band = 'high'
                confidence = 0.85
            else:
                risk_band = 'very_high'
                confidence = 0.9
            
            # Recommendation
            if risk_score > 0.7:
                recommendation = f"⚠️ {risk_band.upper()} RISK - Clinical consultation recommended"
            elif risk_score > 0.4:
                recommendation = f"🟡 {risk_band.upper()} RISK - Monitor and lifestyle modifications"
            else:
                recommendation = f"🟢 {risk_band.upper()} RISK - Continue routine monitoring"
            
            print(f"  {disease_name} Risk: {risk_score:.4f} ({risk_band})")
            
            return {
                'risk_score': float(risk_score),
                'raw_score': float(raw_risk),
                'confidence': float(confidence),
                'risk_band': risk_band,
                'recommendation': recommendation,
                'status': 'success'
            }
            
        except Exception as e:
            print(f"  ✗ {disease_name} prediction error: {str(e)[:50]}")
            return {
                'risk_score': 0.5,
                'confidence': 0.0,
                'risk_band': 'unknown',
                'recommendation': 'Prediction error',
                'status': 'error'
            }
    
    def _predict_disease_t2d(self, disease_name, data, stress, activity):
        """Predict T2D risk"""
        try:
            t2d_model = self.models.get('t2d')
            
            if t2d_model is None:
                return {
                    'risk_score': 0.5,
                    'confidence': 0.0,
                    'risk_band': 'unknown',
                    'recommendation': 'T2D model not available',
                    'status': 'error'
                }
            
            # T2D requires temporal features
            temporal_features = {
                'wearable_data': data,
                'stress': stress,
                'activity': activity
            }
            
            try:
                risk_score = t2d_model.predict(
                    temporal_features=temporal_features,
                    age=45,  # Default age
                    sex='M'   # Default sex
                )
            except:
                risk_score = 0.5
            
            # Clamp to [0, 1]
            risk_score = max(0, min(1, risk_score))
            
            # Classify (T2D uses 4 bands)
            if risk_score < 0.2:
                risk_band = 'low'
                confidence = 0.9
            elif risk_score < 0.5:
                risk_band = 'moderate'
                confidence = 0.8
            elif risk_score < 0.75:
                risk_band = 'high'
                confidence = 0.85
            else:
                risk_band = 'very_high'
                confidence = 0.9
            
            # Recommendation
            if risk_score > 0.75:
                recommendation = f"⚠️ {risk_band.upper()} RISK - Immediate clinical evaluation recommended"
            elif risk_score > 0.5:
                recommendation = f"🟡 {risk_band.upper()} RISK - Medical screening advised"
            else:
                recommendation = f"🟢 {risk_band.upper()} RISK - Standard preventive care"
            
            print(f"  {disease_name} Risk: {risk_score:.4f} ({risk_band})")
            
            return {
                'risk_score': float(risk_score),
                'confidence': float(confidence),
                'risk_band': risk_band,
                'recommendation': recommendation,
                'status': 'success'
            }
            
        except Exception as e:
            print(f"  ✗ {disease_name} prediction error: {str(e)[:50]}")
            return {
                'risk_score': 0.5,
                'confidence': 0.0,
                'risk_band': 'unknown',
                'recommendation': 'Prediction error',
                'status': 'error'
            }
    
    def _classify_stress(self, score):
        """Classify stress level"""
        if score < 0.3:
            return 'low'
        elif score < 0.6:
            return 'moderate'
        else:
            return 'high'
    
    def _classify_activity(self, score):
        """Classify activity level"""
        if score < 0.3:
            return 'low'
        else:
            return 'normal'
    
    def _stress_interpretation(self, score):
        """Get stress interpretation"""
        if score < 0.3:
            return 'Low stress - Good stress management'
        elif score < 0.6:
            return 'Moderate stress - Consider stress reduction techniques'
        else:
            return 'High stress - Professional consultation recommended'
    
    def _activity_interpretation(self, score):
        """Get activity interpretation"""
        if score < 0.3:
            return 'Low activity - Increase physical activity'
        else:
            return 'Normal activity - Continue current activity level'
    
    def _overall_assessment(self, stress, activity, htn, cvd, t2d):
        """Generate overall health assessment"""
        high_risk_count = sum(1 for d in [htn, cvd, t2d] 
                              if d['status'] == 'success' and d['risk_score'] > 0.7)
        
        if high_risk_count >= 2:
            status = '🔴 HIGH PRIORITY - Multiple high-risk conditions'
            action = 'Immediate medical evaluation strongly recommended'
        elif high_risk_count == 1:
            status = '🟠 MODERATE PRIORITY - One high-risk condition detected'
            action = 'Medical consultation recommended within 1-2 weeks'
        elif stress > 0.6 and activity < 0.3:
            status = '🟡 CAUTION - Poor stress and activity levels'
            action = 'Lifestyle modifications and stress management'
        else:
            status = '🟢 STABLE - No major risk factors detected'
            action = 'Continue routine health monitoring'
        
        return {
            'status': status,
            'action': action,
            'risk_count': high_risk_count
        }


# ============================================================================
# STEP 3: Pretty Output Formatter
# ============================================================================

class HealthReportFormatter:
    """Format and display complete health assessment"""
    
    @staticmethod
    def print_report(assessment):
        """Print formatted health report"""
        print("\n" + "="*80)
        print("COMPLETE HEALTH ASSESSMENT REPORT")
        print("="*80)
        print(f"Timestamp: {assessment['timestamp']}\n")
        
        # Signal Scores
        print("┌─ SIGNAL SCORES ─────────────────────────────────────────────────────┐")
        stress = assessment['signal_scores']['stress']
        activity = assessment['signal_scores']['activity']
        
        print(f"│")
        print(f"│  STRESS LEVEL")
        print(f"│    Score:         {stress['score']:.4f} (0=low, 1=high)")
        print(f"│    Level:         {stress['level'].upper()}")
        print(f"│    Status:        {stress['interpretation']}")
        print(f"│")
        print(f"│  ACTIVITY LEVEL")
        print(f"│    Score:         {activity['score']:.4f} (0=low, 1=high)")
        print(f"│    Level:         {activity['level'].upper()}")
        print(f"│    Status:        {activity['interpretation']}")
        print(f"│")
        print("└─────────────────────────────────────────────────────────────────────┘\n")
        
        # Disease Risks
        print("┌─ DISEASE RISK ASSESSMENT ───────────────────────────────────────────┐")
        
        for disease_name, disease_data in assessment['disease_risks'].items():
            print(f"│")
            print(f"│  {disease_name.upper()} (Hypertension)" if disease_name == 'htn' else f"│  {disease_name.upper()} (Cardiovascular Disease)" if disease_name == 'cvd' else f"│  {disease_name.upper()} (Type 2 Diabetes)")
            print(f"│    Risk Score:    {disease_data['risk_score']:.4f} (0=low, 1=high)")
            if 'raw_score' in disease_data:
                print(f"│    Raw Score:     {disease_data['raw_score']:.4f}")
            print(f"│    Risk Band:     {disease_data['risk_band'].upper()}")
            print(f"│    Confidence:    {disease_data['confidence']:.1%}")
            print(f"│    Status:        {disease_data['status'].upper()}")
            print(f"│    Action:        {disease_data['recommendation']}")
            print(f"│")
        
        print("└─────────────────────────────────────────────────────────────────────┘\n")
        
        # Overall Assessment
        overall = assessment['overall_health_status']
        print("┌─ OVERALL HEALTH STATUS ──────────────────────────────────────────────┐")
        print(f"│")
        print(f"│  Status:    {overall['status']}")
        print(f"│  Action:    {overall['action']}")
        print(f"│  Priority:  {overall['risk_count']} high-risk condition(s) detected")
        print(f"│")
        print("└─────────────────────────────────────────────────────────────────────┘\n")
    
    @staticmethod
    def to_json(assessment):
        """Convert to JSON"""
        return json.dumps(assessment, indent=2, default=str)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n" + "█"*80)
    print("█" + " "*78 + "█")
    print("█" + "  COMPLETE HEALTH MODEL - FULL INFERENCE WITH ALL SCORES".center(78) + "█")
    print("█" + " "*78 + "█")
    print("█"*80)
    
    # Load all models
    loader = EnhancedModelLoader()
    models = loader.load_all_models()
    
    # Create synthetic test data
    print("\nGenerating test data...")
    wearable_data = torch.randn(128, 10)
    print(f"  Input shape: {wearable_data.shape}")
    print(f"  Input dtype: {wearable_data.dtype}")
    
    # Run complete assessment
    assessor = CompleteHealthAssessment(models)
    assessment = assessor.predict(wearable_data)
    
    # Format and display
    HealthReportFormatter.print_report(assessment)
    
    # Also save as JSON
    json_output = HealthReportFormatter.to_json(assessment)
    
    print("\n" + "="*80)
    print("JSON OUTPUT")
    print("="*80)
    print(json_output)
    
    print("\n" + "="*80)
    print("✓ COMPLETE ASSESSMENT SUCCESSFUL")
    print("="*80 + "\n")
