import pandas as pd

class POIEngine:
    def detect_fvg(self, df: pd.DataFrame):
        df["fvg"] = 0
        for i in range(2, len(df)):
            if df["low"].iloc[i] > df["high"].iloc[i-2]:
                df.loc[i, "fvg"] = 1
            if df["high"].iloc[i] < df["low"].iloc[i-2]:
                df.loc[i, "fvg"] = -1
        return df
