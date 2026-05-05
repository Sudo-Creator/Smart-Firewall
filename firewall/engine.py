import json
import ipaddress

class Firewall:
    def __init__(self, rules_file):
        with open(rules_file) as f:
            # Sort by priority (lower number = higher priority)
            self.rules = sorted(json.load(f), key=lambda x: x["priority"])

    def check_packet(self, packet):
        for rule in self.rules:
            if self.match_rule(packet, rule):
                return rule["action"], rule["id"], rule["name"]
        return "block", None, "Implicit Deny"

    def match_rule(self, packet, rule):
        return (
            self.match_ip(rule["source"], packet.get("source")) and
            self.match_ip(rule["destination"], packet.get("destination")) and
            self.match_port(rule["port"], packet.get("port")) and
            self.match_protocol(rule["protocol"], packet.get("protocol")) and
            self.match_direction(rule["direction"], packet.get("direction"))
        )

    def match_ip(self, rule_ip, packet_ip):
        if rule_ip == "any":
            return True
        try:
            return ipaddress.ip_address(packet_ip) in ipaddress.ip_network(rule_ip, strict=False)
        except:
            return False

    def match_port(self, rule_port, packet_port):
        return rule_port == "any" or rule_port == packet_port

    def match_protocol(self, rule_proto, packet_proto):
        return rule_proto == "any" or rule_proto.lower() == packet_proto.lower()

    def match_direction(self, rule_dir, packet_dir):
        return rule_dir == "any" or rule_dir == packet_dir
