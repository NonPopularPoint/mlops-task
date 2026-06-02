import json
import tempfile
import os

from app.metrics_writer import write_success_metrics, write_error_metrics


def test_success_metrics_format():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        path = f.name

    write_success_metrics(path, 'v1', 9996, 0.4991, 127, 42)

    with open(path, 'r') as f:
        data = json.load(f)

    assert data['version'] == 'v1'
    assert data['rows_processed'] == 9996
    assert data['metric'] == 'signal_rate'
    assert data['value'] == 0.4991
    assert data['latency_ms'] == 127
    assert data['seed'] == 42
    assert data['status'] == 'success'

    os.unlink(path)


def test_success_metrics_rounding():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        path = f.name

    write_success_metrics(path, 'v1', 100, 0.49999, 100, 42)

    with open(path, 'r') as f:
        data = json.load(f)

    assert data['value'] == 0.5

    os.unlink(path)


def test_error_metrics_format():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        path = f.name

    write_error_metrics(path, 'v1', 'Something went wrong')

    with open(path, 'r') as f:
        data = json.load(f)

    assert data['version'] == 'v1'
    assert data['status'] == 'error'
    assert data['error_message'] == 'Something went wrong'

    os.unlink(path)


def test_latency_truncated_to_int():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        path = f.name

    write_success_metrics(path, 'v1', 100, 0.5, 127.9, 42)

    with open(path, 'r') as f:
        data = json.load(f)

    assert data['latency_ms'] == 127
    assert isinstance(data['latency_ms'], int)

    os.unlink(path)
