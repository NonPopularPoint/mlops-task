import json
import tempfile
import os
import subprocess
import sys

DATA_CSV = "timestamp,open,high,low,close,volume_btc,volume_usd\n" + \
    "\"2024-01-01 00:00:00,100.0,110.0,90.0,105.0,1.0,100.0\"\n" + \
    "\"2024-01-01 00:01:00,105.0,115.0,95.0,102.0,2.0,200.0\"\n" + \
    "\"2024-01-01 00:02:00,102.0,108.0,98.0,107.0,1.5,150.0\"\n" + \
    "\"2024-01-01 00:03:00,107.0,112.0,100.0,110.0,1.2,120.0\"\n" + \
    "\"2024-01-01 00:04:00,110.0,120.0,108.0,109.0,3.0,300.0\"\n"


def test_full_pipeline_success():
    with tempfile.TemporaryDirectory() as tmpdir:
        data_path = os.path.join(tmpdir, 'test_data.csv')
        config_path = os.path.join(tmpdir, 'test_config.yaml')
        output_path = os.path.join(tmpdir, 'metrics.json')
        log_path = os.path.join(tmpdir, 'run.log')

        with open(data_path, 'w') as f:
            f.write(DATA_CSV)

        with open(config_path, 'w') as f:
            f.write("seed: 42\nwindow: 3\nversion: \"v1\"\n")

        result = subprocess.run([
            sys.executable, 'run.py',
            '--input', data_path,
            '--config', config_path,
            '--output', output_path,
            '--log-file', log_path
        ], capture_output=True, text=True)

        assert result.returncode == 0

        with open(output_path, 'r') as f:
            metrics = json.load(f)

        assert metrics['status'] == 'success'
        assert metrics['version'] == 'v1'
        assert metrics['rows_processed'] == 5
        assert 'latency_ms' in metrics
        assert isinstance(metrics['latency_ms'], int)

        assert os.path.exists(log_path)


def test_full_pipeline_missing_config():
    with tempfile.TemporaryDirectory() as tmpdir:
        data_path = os.path.join(tmpdir, 'test_data.csv')
        output_path = os.path.join(tmpdir, 'metrics.json')
        log_path = os.path.join(tmpdir, 'run.log')

        with open(data_path, 'w') as f:
            f.write(DATA_CSV)

        result = subprocess.run([
            sys.executable, 'run.py',
            '--input', data_path,
            '--config', os.path.join(tmpdir, 'nonexistent.yaml'),
            '--output', output_path,
            '--log-file', log_path
        ], capture_output=True, text=True)

        assert result.returncode != 0

        with open(output_path, 'r') as f:
            metrics = json.load(f)

        assert metrics['status'] == 'error'
        assert 'error_message' in metrics
