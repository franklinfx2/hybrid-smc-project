import pandas as pd

class LiquidityEngine:

    def find_equal_highs(self, df: pd.DataFrame, tolerance=0.0001, lookback=5):
        """
        Detect equal highs / liquidity pools based on candle clusters.
        """
        eq = df["high"].rolling(lookback).apply(
            lambda x: max(x) - min(x) < tolerance,
            raw=True
        )

        df["eq_high"] = eq.fillna(0).astype(int)
        return df

    def find_equal_lows(self, df: pd.DataFrame, tolerance=0.0001, lookback=5):
        """
        Detect equal lows / liquidity pools based on candle clusters.
        """
        eq = df["low"].rolling(lookback).apply(
            lambda x: max(x) - min(x) < tolerance,
            raw=True
        )

        df["eq_low"] = eq.fillna(0).astype(int)
        return df

    def run(self, df: pd.DataFrame, tolerance=0.0001, lookback=5):
        """
        Full liquidity detection pipeline.
        """
        df = self.find_equal_highs(df, tolerance, lookback)
        df = self.find_equal_lows(df, tolerance, lookback)
        return df


# ----------------------------------------------------------
# Standalone execution block
# ----------------------------------------------------------
    import pandas as pd
if __name__ == "__main__":
    

    print("Loading sample.csv...")

    df = pd.read_csv(r"C:\Users\ADMIN\hybrid-smc-project\data\sample.csv")

    engine = LiquidityEngine()
    result = engine.run(df)

    print("=== Processed Liquidity Levels ===")
    print(result.tail())

    print("\nDone.")
