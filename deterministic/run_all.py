print("=== SYSTEM VALIDATION START ===")

# 1. IMPORT TEST
try:
    from deterministic.liquidity_engine import LiquidityEngine
    print("[OK] LiquidityEngine imported.")
except Exception as e:
    print("[FAIL] LiquidityEngine import:", e)

try:
    from deterministic.structure_detector import StructureDetector
    print("[OK] StructureDetector imported.")
except Exception as e:
    print("[FAIL] StructureDetector import:", e)

try:
    from deterministic.bos_choch_detector import BOSCHOCHDetector
    print("[OK] BOS/CHOCH Detector imported.")
except Exception as e:
    print("[FAIL] BOS/CHOCH Detector import:", e)

try:
    from deterministic.fvg_detector import FVGDetector
    print("[OK] FVG Detector imported.")
except Exception as e:
    print("[FAIL] FVG Detector import:", e)

try:
    from deterministic.orderblock_detector import OrderBlockDetector
    print("[OK] OrderBlockDetector imported.")
except Exception as e:
    print("[FAIL] OrderBlockDetector import:", e)

try:
    from deterministic.entry_model import EntryModel
    print("[OK] EntryModel imported.")
except Exception as e:
    print("[FAIL] EntryModel import:", e)

try:
    from hybrid_algo.backtester import Backtester
    print("[OK] Backtester imported.")
except Exception as e:
    print("[FAIL] Backtester import:", e)


print("\n--- Data Load Test ---")
import pandas as pd
try:
    df = pd.read_csv(r"C:\Users\ADMIN\hybrid-smc-project\data\sample.csv")
    print("[OK] Data loaded:", df.shape)
except Exception as e:
    print("[FAIL] Data loading:", e)


print("\n--- Liquidity Engine Test ---")
try:
    engine = LiquidityEngine()
    df_liq = engine.run(df.copy())
    print("[OK] Liquidity engine output:", df_liq.tail())
except Exception as e:
    print("[FAIL] Liquidity Engine:", e)


print("\n--- Backtester Full Run Test ---")
try:
    bt = Backtester()
    summary = bt.run_full_backtest(df)
    print("[OK] Backtester returned summary:", summary)
except Exception as e:
    print("[FAIL] Backtester:", e)


print("\n=== SYSTEM VALIDATION END ===")
