import yaml
from typing import Any


def load_config(path: str) -> dict[str, Any]:
    with open(path, 'r') as f:
        config = yaml.safe_load(f)
    return config
