def health_state_to_app(state):
    """
    Converts raw unified health state into FINAL app output.
    This function defines the ONLY output format the app sees.
    """

    # Stress level mapping
    if state["stress"] > 0.75:
        stress_level = "high"
    elif state["stress"] > 0.4:
        stress_level = "moderate"
    else:
        stress_level = "low"

    # Activity level mapping
    if state["activity"] < 0.3:
        activity_level = "low"
    else:
        activity_level = "normal"

    # FINAL output
    return {
        "stress_level": stress_level,
        "activity_level": activity_level,
        "risks": state["diseases"]
    }
