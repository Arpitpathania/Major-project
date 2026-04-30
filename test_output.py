import torch
import json

from inference.load_models import load_all_models
from inference.run_pipeline import run_pipeline
from inference.health_state import health_state_to_app


def test_final_output():
    models = load_all_models()

    # Replace later with real wearable data
    wearable_window = torch.randn(128, 10)

    # Step 1: Raw model output
    raw_state = run_pipeline(wearable_window, models)

    # Step 2: App-ready output
    final_output = health_state_to_app(raw_state)

    print("\n=== FINAL APP OUTPUT ===")
    print(json.dumps(final_output, indent=2))


if __name__ == "__main__":
    test_final_output()
