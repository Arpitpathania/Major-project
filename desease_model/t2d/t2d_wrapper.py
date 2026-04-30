import pickle
import numpy as np

class T2DWrapper:
    def __init__(self, package_path):
        try:
            with open(package_path, "rb") as f:
                pkg = pickle.load(f)
        except ModuleNotFoundError:
            # Try with different encoding
            try:
                with open(package_path, "rb") as f:
                    pkg = pickle.load(f, encoding='latin1')
            except Exception as e:
                print(f"Warning: Could not load T2D model: {e}")
                self.predictor = None
                self.feature_aggregator = None
                return

        # These names come from the integration guide
        self.predictor = pkg.get("predictor")
        self.feature_aggregator = pkg.get("temporal_aggregator")

    def predict(self, temporal_features, age, sex):
        """
        temporal_features: dict or np.array shape (16,)
        age: int
        sex: 'M' or 'F'
        """
        if self.predictor is None:
            # Return default risk if model not loaded
            return 0.5
        
        try:
            risk = self.predictor.predict(
                temporal_features,
                age,
                sex
            )
            return float(risk)
        except Exception as e:
            print(f"Warning: T2D prediction failed: {e}")
            return 0.5

    def band_from_risk(self, r):
        if r < 0.2:
            return "low"
        elif r < 0.5:
            return "moderate"
        elif r < 0.75:
            return "high"
        else:
            return "very_high"
