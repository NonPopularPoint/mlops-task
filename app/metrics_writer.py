import json


def write_success_metrics(path: str, version: str, rows_processed: int,
                           signal_rate: float, latency_ms: int, seed: int) -> None:
    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": int(latency_ms),
        "seed": seed,
        "status": "success"
    }
    with open(path, 'w') as f:
        json.dump(metrics, f, indent=2)


def write_error_metrics(path: str, version: str, error_message: str) -> None:
    metrics = {
        "version": version,
        "status": "error",
        "error_message": error_message
    }
    with open(path, 'w') as f:
        json.dump(metrics, f, indent=2)
