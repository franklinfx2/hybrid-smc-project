from deterministic.structure_detector import StructureDetector
from deterministic.liquidity_engine import LiquidityEngine
from deterministic.poi_engine import POIEngine
from ai_model.structure_classifier import StructureClassifier

class HybridEngine:
    def __init__(self):
        self.struct = StructureDetector()
        self.liq = LiquidityEngine()
        self.poi = POIEngine()
        self.ai = StructureClassifier()

    def process(self, df):
        df = self.struct.detect(df)
        df = self.liq.find_equal_highs(df)
        df = self.liq.find_equal_lows(df)
        df = self.poi.detect_fvg(df)
        df["ai_pred"] = self.ai.predict(df)
        return df
