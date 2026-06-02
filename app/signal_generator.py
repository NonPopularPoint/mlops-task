import pandas as pd
from typing import Any


def generate_signals(df: pd.DataFrame, window: int) -> tuple[Any, int]:
    rolling_mean = df['close'].rolling(window=window).mean()

    valid = rolling_mean.notna()
    close_valid = df.loc[valid, 'close']
    mean_valid = rolling_mean[valid]

    signals = (close_valid > mean_valid).astype(int)
    total_signals = len(signals)

    return signals, total_signals
