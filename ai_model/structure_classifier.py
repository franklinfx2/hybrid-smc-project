import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from joblib import dump, load
import os

class StructureClassifier:
    def __init__(self):
        self.model_path = "ai_model/structure_model.pkl"
        self.model = RandomForestClassifier(n_estimators=80)

    def train(self, df):
        # Use OHLC data as features
        X = df[["open", "high", "low", "close"]]
        # Target: next bar BOS (-1, 0, 1)
        y = df["bos"].shift(-1).fillna(0)
        self.model.fit(X, y)
        # Save the model
        os.makedirs("ai_model", exist_ok=True)
        dump(self.model, self.model_path)

    def predict(self, df):
        # Load model if exists
        if os.path.exists(self.model_path):
            model = load(self.model_path)
        else:
            model = self.model
        X = df[["open", "high", "low", "close"]]
        return model.predict(X)
