from db import add_to_blocklist

def mitigate_attack(ip, reason="DDoS Attack"):
    add_to_blocklist(ip, reason)
    return f"IP {ip} blocked successfully!"