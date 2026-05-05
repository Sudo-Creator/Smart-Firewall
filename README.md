# 🔥 Smart Firewall System

![Linux](https://img.shields.io/badge/OS-Linux-orange?logo=linux)
![Python](https://img.shields.io/badge/Language-Python-blue?logo=python)
![Security](https://img.shields.io/badge/Category-Network%20Security-red)

A multi-layered firewall solution featuring a Python-based simulation engine and a Bash-driven Linux kernel enforcement tool. 

---

## 📌 Overview
The **Smart Firewall System** is a two-phase security tool that separates policy simulation from kernel enforcement. This allows you to iterate on firewall rules safely without risking system lockouts.

`[ Define Rules ]` → `[ Simulate with Python ]` → `[ Enforce with Bash ]` → `[ Verify with iptables ]`

| Phase | Tool | What it does |
| :--- | :--- | :--- |
| **1. Define** | `Rules.json` | Write human-readable firewall policy |
| **2. Simulate** | `cli.py` + `engine.py` | Dry-run packet tests — no system changes |
| **3. Enforce** | `apply.sh` | Push rules to the Linux kernel via iptables |
| **4. Verify** | `iptables -L` | Inspect live kernel rule counters |

---

## ✨ Features
*   **🔍 Stateful Inspection** — Automatically allows `ESTABLISHED` and `RELATED` connections to prevent drops.
*   **🏆 Priority-Based Rules** — Rules evaluated by priority level (0 = highest precedence).
*   **📄 JSON Rule Engine** — Human-readable, version-controllable policy in `Rules.json`.
*   **🛡️ Default Deny Policy** — All unmatched inbound traffic is silently **DROPPED**.
*   **🖥️ CLI Simulation Mode** — Test any packet scenario safely before going live.
*   **🔧 iptables Integration** — Direct enforcement via the Linux kernel netfilter framework.
*   **📝 Event Logging** — All firewall decisions are recorded via `logger.py`.

---

## 📁 Project Structure
```text
smart-firewall/
├── firewall/
│   ├── __init__.py         # Package initializer
│   ├── engine.py           # Core rule-matching logic
│   └── logger.py           # Decision logging handler
├── Rules.json              # Central firewall policy definitions
├── cli.py                  # CLI simulation and testing tool
├── apply.sh                # Bash script — pushes rules to the Linux kernel
├── requirements.txt        # Dependencies
└── README.md

⚙️ Installation & Setup
Prerequisites

    Linux OS (Kali Linux recommended)

    Python 3.8+

    iptables (pre-installed on most Linux distros)

    jq (for JSON parsing in Bash)

Steps

    Clone the repository
    Bash

git clone [https://github.com/Sudo-Creator/smart-firewall.git](https://github.com/Sudo-Creator/smart-firewall.git)
cd smart-firewall

Install system dependency
Bash

    sudo apt update && sudo apt install jq -y


---

## 💻 Usage

### 🧪 Simulation Mode
Test rules without touching the system:
```bash
python3 cli.py --source 192.168.1.10 --port 80 --protocol tcp

🚀 Live Enforcement

Apply the Rules.json configuration to the kernel:
Bash

chmod +x apply.sh
sudo ./apply.sh

🔎 Verify Active Rules
Bash

sudo iptables -L -n -v

🛡️ Security Logic (First-Match Principle)

The engine processes every packet through a strict chain—the first match wins:

    ESTABLISHED / RELATED → ALLOW (prevents cutting active connections)

    Loopback (127.0.0.1) → ALLOW (internal system stability)

    Rules.json entries → Evaluated by PRIORITY (0 first)

    Everything else → DROP (default deny — nothing slips through)

⚠️ Security Notice

This project is a learning and demonstration tool. Always:

    Test rules with cli.py before running apply.sh.

    Have physical/console access when modifying firewall rules on remote systems.

    Keep Rules.json private if it contains sensitive network topology.
