from contextlib import contextmanager
from pathlib import Path


@contextmanager
def open_datasets(filepath):
    """Open a counted text dataset and yield its count and a streaming reader."""
    with Path(filepath).open(encoding="utf-8-sig") as source:
        lines = (line.strip() for line in source if line.strip())
        header = next(lines, None)
        if header is None:
            raise ValueError("Input file is empty.")
        try:
            count = int(header)
        except ValueError as error:
            raise ValueError("Dataset count must be a positive integer.") from error
        if count < 1:
            raise ValueError("Dataset count must be a positive integer.")
        yield count, _read_instances(lines, count)


def _read_instances(lines, count):
    for index in range(1, count + 1):
        line = next(lines, None)
        if line is None:
            raise ValueError("Dataset count does not match the file header.")
        try:
            dataset = list(map(int, line.split()))
        except ValueError as error:
            raise ValueError(f"Dataset {index} contains an invalid integer.") from error
        if any(value < 0 for value in dataset):
            raise ValueError(f"Dataset {index} contains a negative number.")
        yield dataset
    if next(lines, None) is not None:
        raise ValueError("Dataset count does not match the file header.")
