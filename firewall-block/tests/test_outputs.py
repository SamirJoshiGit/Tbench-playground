import subprocess


def test_outputs():
    """Check that iptables rule for blocking port 8080 exists."""

    result = subprocess.run(
        ["iptables", "-C", "INPUT", "-p", "tcp", "--dport", "8080", "-j", "DROP"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    assert result.returncode == 0, "iptables rule for port 8080 not found"