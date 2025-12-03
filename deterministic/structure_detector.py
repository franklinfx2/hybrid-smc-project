import pandas as pd

class StructureDetector:
    def __init__(self, lookback=20):
        self.lookback = lookback

    def detect(self, df: pd.DataFrame):
        df["swing_high"] = (df["high"] == df["high"].rolling(self.lookback).max()).astype(int)
        df["swing_low"] = (df["low"] == df["low"].rolling(self.lookback).min()).astype(int)

        df["bos"] = 0
        for i in range(1, len(df)):
            if df["swing_high"].iloc[i] and df["high"].iloc[i] > df["high"].iloc[:i].max():
                df.loc[i, "bos"] = 1
            if df["swing_low"].iloc[i] and df["low"].iloc[i] < df["low"].iloc[:i].min():
                df.loc[i, "bos"] = -1

        return df
