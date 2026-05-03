import subprocess

def test_firewall_rule_present():
    result = subprocess.run(
        ["iptables", "-C", "INPUT", "-p", "tcp", "--dport", "8080", "-j", "DROP"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, "DROP rule for TCP/8080 not found"