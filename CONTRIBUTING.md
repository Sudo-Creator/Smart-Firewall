# Contributing to Smart Firewall System

First off, thank you for considering contributing! It's people like you who make the security community great.

## 🛠️ How Can I Contribute?

### Reporting Bugs
- Check the Issues tab to see if the bug has already been reported.
- If not, open a new issue. Include your OS version, the `Rules.json` you used, and the output of `sudo iptables -L`.

### Suggesting Enhancements
- We are always looking for new simulation features in `engine.py`! 
- Please open an issue first to discuss the idea before starting work.

### Pull Requests
1. Fork the repo and create your branch from `main`.
2. Ensure your code follows the existing structure in `firewall/`.
3. If you add a new rule type, update `cli.py` to support it.
4. Document any changes in the `README.md`.

## 🧪 Testing
Before submitting a Pull Request, run the simulation tool to ensure no regressions:
`python3 cli.py --source 1.2.3.4 --port 443 --protocol tcp`

## ⚖️ License
By contributing, you agree that your contributions will be licensed under the project's MIT License.
