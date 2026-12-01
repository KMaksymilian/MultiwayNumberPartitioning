from itertools import chain


def validate_partitions(original_dataset, partitions, k):
    """Check the group count and preserve the multiplicity of every value."""
    return (
        len(partitions) == k
        and sorted(original_dataset) == sorted(chain.from_iterable(partitions))
    )
