import sqlite3

DB_NAME = "cybersentinel.db"


def view_attacks():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attacks")

    rows = cursor.fetchall()

    print("\n📊 Attack History\n")

    for row in rows:
        print(f"""
ID: {row[0]}
IP: {row[1]}
Attack Type: {row[2]}
Attempts: {row[3]}
Threat Score: {row[4]}
Reports: {row[5]}
Risk Level: {row[6]}
Timestamp: {row[7]}
--------------------------
""")

    conn.close()


if __name__ == "__main__":
    view_attacks()