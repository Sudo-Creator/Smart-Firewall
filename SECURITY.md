# Security Policy

## ⚠️ Important Notice

This project is a **learning and demonstration tool** for network security concepts. It is designed to be run in a controlled, personal lab environment.

**Do not deploy this on production systems without a thorough security review.**

## Supported Versions

| Version | Supported |
|---------|-----------|
| latest (main) | ✅ Yes |

## 🔒 Reporting a Vulnerability

If you discover a security issue in this project:

1. **Do not open a public issue.**
2. Email the maintainer directly on flexdey6@gmail.com or use GitHub's private vulnerability reporting.
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact

You can expect a response within **72 hours**.

## 🛡️ Responsible Use

- Only run `apply.sh` on systems you own or have explicit permission to test.
- Misconfigured `iptables` rules can lock you out of a remote system. Always test with `cli.py` first.
- Keep `Rules.json` out of public repos if it contains sensitive network topology details.
