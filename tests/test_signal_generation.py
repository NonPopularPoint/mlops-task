import pytest
import pandas as pd

from app.signal_generator import generate_signals


def test_simple_case():
    df = pd.DataFrame({'close': [1.0, 2.0, 3.0, 4.0, 5.0]})
    signals, count = generate_signals(df, window=3)
    assert count == 3
    assert list(signals) == [1, 1, 1]


def test_all_below_mean():
    df = pd.DataFrame({'close': [10.0, 9.0, 8.0, 7.0, 6.0]})
    signals, count = generate_signals(df, window=3)
    assert count == 3
    assert list(signals) == [0, 0, 0]


def test_mixed_signals():
    df = pd.DataFrame({'close': [5.0, 5.0, 6.0, 4.0, 7.0]})
    signals, count = generate_signals(df, window=3)
    assert count == 3
    assert list(signals) == [1, 0, 1]


def test_rolling_mean_known_values():
    df = pd.DataFrame({'close': [1.0, 2.0, 3.0, 1.0, 2.0]})
    signals, count = generate_signals(df, window=3)
    assert count == 3
    assert list(signals) == [1, 0, 0]


def test_nan_drop_correct_count():
    df = pd.DataFrame({'close': [1.0, 2.0, 3.0, 4.0, 5.0]})
    signals, count = generate_signals(df, window=5)
    assert count == 1
    assert len(signals) == 1


def test_signal_rate():
    df = pd.DataFrame({'close': [10.0, 9.0, 11.0, 9.0, 10.0]})
    signals, count = generate_signals(df, window=2)
    rate = signals.mean()
    assert rate == 0.5


def test_large_window():
    df = pd.DataFrame({'close': [float(i) for i in range(20)]})
    signals, count = generate_signals(df, window=10)
    assert count == 11
    assert list(signals[:5]) == [1, 1, 1, 1, 1]


def test_window_equals_one():
    df = pd.DataFrame({'close': [1.0, 2.0, 3.0]})
    signals, count = generate_signals(df, window=1)
    assert count == 3
    assert list(signals) == [0, 0, 0]
