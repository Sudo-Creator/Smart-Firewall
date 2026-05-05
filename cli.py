import argparse
from firewall.engine import Firewall
from firewall.logger import log_decision

parse = argparse.ArgumentParser(description="Smart Firewall CLI")

parse.add_argument("--source", required=True, help="Source IP address")
parse.add_argument("--destination", required=True, help="Destination IP address")
parse.add_argument("--port", type=int, required=True, help="Port number")
parse.add_argument("--direction", default="inbound", help="Traffic direction")
parse.add_argument("--protocol", default="tcp", help="Protocol (tcp/udp)")

args = parse.parse_args()

packet = {
    "source": args.source,
    "destination": args.destination,
    "port": args.port,
    "protocol": args.protocol,
    "direction": args.direction
}

fw = Firewall("Rules.json")

action, rule_id, rule_name = fw.check_packet(packet)

print(f"Decision: {action.upper()} | Rule: {rule_name} (ID: {rule_id})")

log_decision(packet, action, rule_id)
