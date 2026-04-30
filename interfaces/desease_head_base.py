class DiseaseOutput:
    """
    Unified disease output contract.
    ALL disease heads must resolve to this structure.
    """

    def __init__(self, risk, band, trend):
        self.risk = float(risk)        # 0.0 – 1.0
        self.band = band               # low | moderate | high | very_high
        self.trend = trend             # up | down | stable

    def to_dict(self):
        return {
            "risk": self.risk,
            "band": self.band,
            "trend": self.trend
        }
