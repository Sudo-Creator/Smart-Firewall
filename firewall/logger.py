from datetime import datetime

def log_decision(packet, action, rule_id):
    with open("logs.txt", "a") as f:
        f.write(f"{datetime.now()} | ACTION: {action} | RULE: {rule_id} | PACKET: {packet}\n")
