import sys
import os
import torch
import pickle

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from desease_model.t2d.t2d_wrapper import T2DWrapper


def load_torch(path):
    """Load a PyTorch model from file"""
    try:
        return torch.load(path, map_location='cpu')
    except Exception as e:
        print(f"Warning: Could not load torch model from {path}: {e}")
        return None


def load_pickle(path):
    """Load a pickle file"""
    try:
        with open(path, 'rb') as f:
            return pickle.load(f)
    except Exception as e:
        try:
            # Try with different encoding
            with open(path, 'rb') as f:
                return pickle.load(f, encoding='latin1')
        except Exception as e2:
            print(f"Warning: Could not load pickle file from {path}: {e} / {e2}")
            return None


def load_all_models():
    return {
        "encoder": load_torch("encoder/encoder.pt"),

        "stress_model": load_pickle("signal_models/stress_model.pkl"),
        "stress_scaler": load_pickle("signal_models/stress_scaler.pkl"),

        "activity_model": load_pickle("signal_models/activity_xgb.pkl"),
        "activity_scaler": load_pickle("signal_models/activity_scaler.pkl"),

        "htn": load_torch("desease_model/htn_student.pt"),
        "htn_calibrator": load_pickle("desease_model/htn_calibrator.pkl"),

        "cvd": load_torch("desease_model/cvd_student.pt"),
        "cvd_calibrator": load_pickle("desease_model/cvd_calibrator.pkl"),

        # Clinical T2D (wrapped)
        "t2d": T2DWrapper(
            "desease_model/t2d/t2d_model_package.pkl"
        )
    }
