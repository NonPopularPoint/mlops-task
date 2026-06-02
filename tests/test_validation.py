import pytest
import pandas as pd

from app.validator import validate_config, validate_data


def test_valid_config_passes():
    config = {'seed': 42, 'window': 5, 'version': 'v1'}
    validate_config(config)


def test_missing_seed_raises():
    config = {'window': 5, 'version': 'v1'}
    with pytest.raises(ValueError, match="seed"):
        validate_config(config)


def test_missing_window_raises():
    config = {'seed': 42, 'version': 'v1'}
    with pytest.raises(ValueError, match="window"):
        validate_config(config)


def test_missing_version_raises():
    config = {'seed': 42, 'window': 5}
    with pytest.raises(ValueError, match="version"):
        validate_config(config)


def test_window_zero_raises():
    config = {'seed': 42, 'window': 0, 'version': 'v1'}
    with pytest.raises(ValueError, match="positive integer"):
        validate_config(config)


def test_window_negative_raises():
    config = {'seed': 42, 'window': -1, 'version': 'v1'}
    with pytest.raises(ValueError):
        validate_config(config)


def test_window_not_int_raises():
    config = {'seed': 42, 'window': 5.5, 'version': 'v1'}
    with pytest.raises(ValueError):
        validate_config(config)


def test_data_has_close_column():
    df = pd.DataFrame({'close': [1.0, 2.0, 3.0]})
    validate_data(df)


def test_data_missing_close_raises():
    df = pd.DataFrame({'open': [1.0, 2.0]})
    with pytest.raises(ValueError, match="close"):
        validate_data(df)


def test_empty_data_raises():
    df = pd.DataFrame()
    with pytest.raises(ValueError, match="empty"):
        validate_data(df)
