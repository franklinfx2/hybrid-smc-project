import pandas as pd
from hybrid_algo.decision_engine import HybridEngine
import argparse

def run_backtest(file_path):
    df = pd.read_csv(file_path)
    engine = HybridEngine()
    df = engine.process(df)
    print(df.tail(10))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Path to CSV file")
    args = parser.parse_args()
    run_backtest(args.data)
