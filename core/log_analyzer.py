from core.alerts import send_alert
from database.database import init_db, save_attack
from collections import defaultdict
from core.threat_intel import check_ip

log_file = "data/logs.txt"
THRESHOLD = 3

already_alerted = set()


def main():

    init_db()

    failed_attempts = defaultdict(int)

    with open(log_file, "r") as file:
        for line in file:

            if "Failed password" in line:

                parts = line.strip().split(" ")
                ip = parts[-1]

                failed_attempts[ip] += 1

    print("\nScanning logs...\n")

    for ip, attempts in failed_attempts.items():

        if attempts >= THRESHOLD and ip not in already_alerted:

            intel = check_ip(ip)

            message = f"""
            🚨 SECURITY ALERT

            Attack Type: Brute Force
            IP: {ip}
            Attempts: {attempts}

            Risk: {intel["risk"]}
            Score: {intel["score"]}
            """

            send_alert(message)

            already_alerted.add(ip)

            print("⚠ SECURITY ALERT\n")
            print("Attack Type: Brute Force")
            print("Source IP:", ip)
            print("Failed Attempts:", attempts)

            save_attack(
                ip,
                "Brute Force",
                attempts,
                intel["score"],
                intel["reports"],
                intel["risk"]
            )

            print("\nThreat Intelligence")
            print("Score:", intel["score"])
            print("Reports:", intel["reports"])
            print("Risk Level:", intel["risk"])

            print("\n------------------------\n")

        else:
            print(f"{ip} - {attempts} failed attempts")


if __name__ == "__main__":
    main()