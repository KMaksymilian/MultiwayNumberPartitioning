from pathlib import Path
from tempfile import NamedTemporaryFile

from dataset_io import open_datasets
from partition_validation import validate_partitions


def _sum_and_values(values):
    return " ".join(map(str, [sum(values), *values]))


def write_lab_output(filepath, k, partition, **options):
    """Save one validated partition per input dataset in the laboratory format."""
    filepath = Path(filepath)
    destination = filepath.with_name(f"{filepath.stem}_output.txt")
    if destination.resolve() == filepath.resolve():
        raise ValueError("The result must not overwrite the input file.")

    temporary = None
    try:
        with open_datasets(filepath) as (count, datasets), NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=destination.parent, delete=False
        ) as output:
            temporary = Path(output.name)
            output.write(f"{count} {k}\n")
            for index, dataset in enumerate(datasets, start=1):
                groups = partition(dataset.copy(), k, **options)
                if not validate_partitions(dataset, groups, k):
                    raise ValueError(f"Invalid partition for dataset {index}.")

                ordered = sorted((sorted(group, reverse=True) for group in groups), reverse=True)
                sums = [sum(group) for group in ordered]
                output.write("\n" + _sum_and_values(dataset) + "\n")
                for group in ordered:
                    output.write(_sum_and_values(group) + "\n")
                output.write(f"{max(sums) - min(sums)}\n")
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return destination
