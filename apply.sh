#!/bin/bash

RULES_FILE="Rules.json"

if [ ! -f "$RULES_FILE" ]; then
    echo "[-] Error: $RULES_FILE not found."
    exit 1
fi

echo "[+] Applying firewall rules from $RULES_FILE (Sorted by Priority)..."

# Flush existing rules
sudo iptables -F

# Set default policies
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT

sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT

#  Allow internal system traffic
sudo iptables -A INPUT -i lo -j ACCEPT

jq -c 'sort_by(.priority) | .[]' $RULES_FILE | while read rule; do
    ACTION=$(echo $rule | jq -r '.action')
    SRC=$(echo $rule | jq -r '.source')
    PORT=$(echo $rule | jq -r '.port')
    PROTO=$(echo $rule | jq -r '.protocol')

    # Convert JSON action to iptables target
    TARGET=$([ "$ACTION" == "block" ] && echo "DROP" || echo "ACCEPT")
    
    CMD="sudo iptables -A INPUT"

    # Add flags only if they aren't "any"
    [ "$SRC" != "any" ] && CMD="$CMD -s $SRC"
    [ "$PROTO" != "any" ] && CMD="$CMD -p $PROTO"
    [ "$PORT" != "any" ] && CMD="$CMD --dport $PORT"
    
    CMD="$CMD -j $TARGET"
    
    echo "[+] Applying: $CMD"
    eval $CMD
done

echo "[+] Rules applied successfully."
