import pandas as pd


def validate_config(config: dict, path: str = "config.yaml") -> None:
    required = ['seed', 'window', 'version']
    for key in required:
        if key not in config:
            raise ValueError(f"{path}: missing required key '{key}'")

    if not isinstance(config['window'], int) or config['window'] < 1:
        raise ValueError(f"{path}: 'window' must be a positive integer, got {config['window']}")


def validate_data(df: pd.DataFrame, path: str = "data.csv") -> None:
    if df.empty:
        raise ValueError(f"{path}: file is empty")

    if 'close' not in df.columns:
        raise ValueError(f"{path}: missing required column 'close'")
