"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""

from pathlib import Path


OUTPUT_FILE = Path("/tmp/blocked_ips.txt")
EXPECTED_FILE = Path("/tests/expected_blocked_ips.txt")


def normalize_lines(path: Path):
    content = path.read_text().splitlines()
    return [line.strip() for line in content if line.strip()]


def test_outputs():
    """Test that the outputs are correct."""

    assert OUTPUT_FILE.exists(), f"Missing output file: {OUTPUT_FILE}"
    assert EXPECTED_FILE.exists(), f"Missing expected file: {EXPECTED_FILE}"

    raw_output = OUTPUT_FILE.read_text()
    raw_expected = EXPECTED_FILE.read_text()

    print("\n=== RAW OUTPUT FILE ===")
    print(repr(raw_output))
    print("=== RAW EXPECTED FILE ===")
    print(repr(raw_expected))

    actual = normalize_lines(OUTPUT_FILE)
    expected = normalize_lines(EXPECTED_FILE)

    print("=== NORMALIZED ACTUAL ===")
    print(actual)
    print("=== NORMALIZED EXPECTED ===")
    print(expected)

    assert actual == sorted(actual), "Output IPs must be sorted in ascending order"

    for line in actual:
        parts = line.split()
        assert len(parts) == 1, f"Each line must contain exactly one IP, got: {line}"

    assert actual == expected, f"Expected {expected}, but got {actual}"