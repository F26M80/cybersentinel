import sqlite3

DB_NAME = "cybersentinel.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attacks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            attack_type TEXT,
            attempts INTEGER,
            threat_score INTEGER,
            reports INTEGER,
            risk_level TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_attack(ip, attack_type, attempts, score, reports, risk):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacks (ip, attack_type, attempts, threat_score, reports, risk_level)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (ip, attack_type, attempts, score, reports, risk))

    conn.commit()
    conn.close()