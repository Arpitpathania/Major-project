import torch
import numpy as np


def aggregate_temporal_features(wearable_window, stress, activity):
    """
    Aggregates temporal features for T2D model
    
    Args:
        wearable_window: tensor of shape (seq_len, features)
        stress: scalar stress value
        activity: scalar activity value
    
    Returns:
        dict with temporal features
    """
    return {
        "wearable_data": wearable_window,
        "stress": stress,
        "activity": activity
    }


def run_pipeline(wearable_window, models, prev_state=None):
    """
    Main pipeline to run all models and generate unified health state
    
    Args:
        wearable_window: tensor of shape (seq_len, features)
        models: dict of loaded models
        prev_state: previous health state for trend calculation
    
    Returns:
        dict with unified health state
    """
    
    # Validate models
    if models is None:
        raise ValueError("Models dict is None")
    
    # Convert to tensor if needed
    if not isinstance(wearable_window, torch.Tensor):
        wearable_window = torch.tensor(wearable_window, dtype=torch.float32)
    
    # Ensure 2D shape
    if len(wearable_window.shape) == 1:
        wearable_window = wearable_window.unsqueeze(0)
    
    diseases = {}
    
    # ==================== STRESS SIGNAL ====================
    try:
        stress_model = models.get("stress_model")
        stress_scaler = models.get("stress_scaler")
        
        if stress_model is not None:
            # Predict stress (typically returns value between 0-1)
            with torch.no_grad():
                if isinstance(stress_model, torch.nn.Module):
                    stress_pred = stress_model(wearable_window.float()).item() if hasattr(stress_model(wearable_window.float()), 'item') else float(stress_model(wearable_window.float())[0])
                else:
                    # Pickle model (sklearn)
                    stress_pred = float(stress_model.predict(wearable_window.numpy())[0])
            
            if stress_scaler is not None:
                stress = float(stress_scaler.transform([[stress_pred]])[0][0])
            else:
                stress = max(0, min(1, stress_pred))  # Clamp to [0,1]
        else:
            stress = 0.5
    except Exception as e:
        print(f"Warning: Error in stress prediction: {e}")
        stress = 0.5
    
    # ==================== ACTIVITY SIGNAL ====================
    try:
        activity_model = models.get("activity_model")
        activity_scaler = models.get("activity_scaler")
        
        if activity_model is not None:
            # Predict activity
            try:
                activity_pred = float(activity_model.predict(wearable_window.numpy())[0])
            except:
                activity_pred = 0.5
            
            if activity_scaler is not None:
                activity = float(activity_scaler.transform([[activity_pred]])[0][0])
            else:
                activity = max(0, min(1, activity_pred))  # Clamp to [0,1]
        else:
            activity = 0.5
    except Exception as e:
        print(f"Warning: Error in activity prediction: {e}")
        activity = 0.5
    
    # ==================== DISEASE PREDICTIONS ====================
    for name in ["htn", "cvd", "t2d"]:
        try:
            if name == "t2d":
                t2d_model = models.get("t2d")
                if t2d_model is None:
                    diseases["t2d"] = None
                    continue
                
                # TEMPORAL FEATURE AGGREGATION (required by T2D)
                temporal_features = aggregate_temporal_features(
                    wearable_window, stress, activity
                )
                
                risk = t2d_model.predict(
                    temporal_features=temporal_features,
                    age=prev_state["age"] if prev_state else 40,
                    sex=prev_state["sex"] if prev_state else "M"
                )
                
                diseases["t2d"] = {
                    "risk": risk,
                    "band": t2d_model.band_from_risk(risk),
                    "trend": "stable"
                }
            else:
                # HTN and CVD models
                model = models.get(name)
                calibrator = models.get(f"{name}_calibrator")
                
                if model is None:
                    diseases[name] = None
                    continue
                
                # Run model
                try:
                    with torch.no_grad():
                        if isinstance(model, torch.nn.Module):
                            output = model(wearable_window.float())
                            if isinstance(output, dict):
                                # If model returns dict (like OrderedDict from torch.jit), extract risk
                                raw_risk = float(list(output.values())[0]) if output else 0.5
                            else:
                                raw_risk = float(output[0] if len(output.shape) > 0 else output)
                        else:
                            raw_risk = float(model.predict(wearable_window.numpy())[0])
                except Exception as e:
                    print(f"Warning: Model inference error for {name}: {e}")
                    raw_risk = 0.5
                
                # Calibrate risk
                if calibrator is not None:
                    try:
                        risk = float(calibrator.predict([[raw_risk]])[0])
                    except:
                        risk = raw_risk
                else:
                    risk = raw_risk
                
                # Assign risk band
                if risk > 0.7:
                    band = "high"
                elif risk > 0.4:
                    band = "moderate"
                else:
                    band = "low"
                
                diseases[name] = {
                    "risk": float(risk),
                    "band": band,
                    "trend": "stable"
                }
        except Exception as e:
            print(f"Warning: Error in {name} prediction: {e}")
            diseases[name] = None
    
    # ==================== UNIFIED HEALTH STATE ====================
    return {
        "stress": float(stress),
        "activity": float(activity),
        "diseases": diseases,
        "timestamp": None
    }
