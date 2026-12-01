import csv
from functools import cache
from pathlib import Path


@cache
def parse_file_version(path, modified_ns, size):
    """Parse one version of a CSV file.

    Args:
        path: the CSV file.
        modified_ns: its modification time in nanoseconds.
        size: its size in bytes.

    Returns:
        The rows as a tuple of dicts.
    """
    with open(path, newline="", encoding="utf-8") as handle:
        return tuple(csv.DictReader(handle))


def read_csv(path):
    """Return the rows of a CSV file as fresh dicts, parsing each version of the file only once.

    Args:
        path: the CSV file.

    Returns:
        A list of row dicts.
    """
    status = Path(path).stat()
    return [dict(row) for row in parse_file_version(Path(path), status.st_mtime_ns, status.st_size)]
