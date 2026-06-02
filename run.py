import argparse
import time
import sys
import json
import numpy as np
import pandas as pd
from io import StringIO

from app.config_loader import load_config
from app.validator import validate_config, validate_data
from app.signal_generator import generate_signals
from app.metrics_writer import write_success_metrics, write_error_metrics
from app.logger import setup_logger


def main():
    parser = argparse.ArgumentParser(
        description="MLOps Batch Signal Pipeline - rolling mean signal from OHLCV data"
    )
    parser.add_argument('--input', default='data.csv', help='Input CSV file (default: data.csv)')
    parser.add_argument('--config', default='config.yaml', help='Config YAML file (default: config.yaml)')
    parser.add_argument('--output', default='metrics.json', help='Output metrics JSON (default: metrics.json)')
    parser.add_argument('--log-file', default='run.log', help='Log file path (default: run.log)')
    args = parser.parse_args()

    logger = setup_logger(args.log_file)
    start = time.perf_counter()

    try:
        config = load_config(args.config)
        logger.info(f"Config loaded: seed={config.get('seed')}, window={config.get('window')}, version={config.get('version')}")

        validate_config(config, args.config)
        logger.info("Config validated successfully")

        seed = config['seed']
        window = config['window']
        version = config['version']
        np.random.seed(seed)

        with open(args.input, 'r') as f:
            raw_lines = f.readlines()

        cleaned = [line.strip().strip('"') for line in raw_lines]
        csv_data = '\n'.join(cleaned)
        df = pd.read_csv(StringIO(csv_data))
        logger.info(f"Loaded {len(df)} rows from {args.input}")

        df['close'] = pd.to_numeric(df['close'], errors='coerce')
        validate_data(df, args.input)
        logger.info("Data validated successfully")

        total_rows = len(df)
        signals, rows_valid = generate_signals(df, window)
        signal_rate = signals.mean()
        ones = int(signals.sum())
        zeros = rows_valid - ones
        logger.info(f"Signals: {ones} ones, {zeros} zeros, rate={signal_rate:.4f} ({rows_valid} valid, {total_rows - rows_valid} dropped)")

    except Exception as e:
        elapsed = time.perf_counter() - start
        logger.error(f"Pipeline failed after {elapsed * 1000:.0f}ms: {e}")
        write_error_metrics(args.output, "v1", str(e))
        with open(args.output, 'r') as f:
            print(f.read())
        sys.exit(1)

    elapsed = time.perf_counter() - start
    latency_ms = int(elapsed * 1000)

    write_success_metrics(
        args.output, version, total_rows,
        signal_rate, latency_ms, seed
    )

    with open(args.output, 'r') as f:
        print(f.read())

    print(f"Done: {total_rows} rows, {rows_valid} signals, rate={signal_rate:.4f}, {latency_ms}ms")
    logger.info(f"Pipeline completed in {latency_ms}ms")


if __name__ == '__main__':
    main()
