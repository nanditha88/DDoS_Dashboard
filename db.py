import sqlite3
import pandas as pd   

def init_db():
    conn = sqlite3.connect("logs.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS traffic_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        packet_rate INTEGER,
        syn_count INTEGER,
        udp_count INTEGER,
        icmp_count INTEGER,
        status TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS blocklist (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        reason TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )""")

    conn.commit()
    conn.close()

def insert_log(packet, status):
    conn = sqlite3.connect("logs.db")
    c = conn.cursor()
    c.execute("INSERT INTO traffic_logs(packet_rate,syn_count,udp_count,icmp_count,status) VALUES(?,?,?,?,?)",
              (packet["packet_rate"], packet["syn_count"], packet["udp_count"], packet["icmp_count"], status))
    conn.commit()
    conn.close()

def get_logs():
    conn = sqlite3.connect("logs.db")
    df = pd.read_sql_query("SELECT * FROM traffic_logs ORDER BY id DESC LIMIT 200", conn)
    conn.close()
    return df

def add_to_blocklist(ip, reason):
    conn = sqlite3.connect("logs.db")
    c = conn.cursor()
    c.execute("INSERT INTO blocklist(ip, reason) VALUES(?,?)", (ip, reason))
    conn.commit()
    conn.close()

def get_blocklist():
    conn = sqlite3.connect("logs.db")
    df = pd.read_sql_query("SELECT * FROM blocklist ORDER BY id DESC", conn)
    conn.close()
    return df