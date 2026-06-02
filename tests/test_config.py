import pytest
import yaml
import tempfile
import os

from app.config_loader import load_config


def test_load_valid_config():
    data = {'seed': 42, 'window': 5, 'version': 'v1'}
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(data, f)
        path = f.name

    result = load_config(path)
    assert result['seed'] == 42
    assert result['window'] == 5
    assert result['version'] == 'v1'

    os.unlink(path)


def test_load_config_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_config('nonexistent.yaml')
