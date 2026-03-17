import os
from dotenv import load_dotenv
import requests


# Load environment variables
load_dotenv()

API_KEY = os.getenv("ABUSEIPDB_API_KEY")

URL = "https://api.abuseipdb.com/api/v2/check"


def calculate_risk(score):
    if score < 10:
        return "LOW"
    elif score < 40:
        return "MEDIUM"
    elif score < 70:
        return "HIGH"
    else:
        return "CRITICAL"


def check_ip(ip):

    headers = {
        "Key": API_KEY,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    response = requests.get(URL, headers=headers, params=params)

    data = response.json()

    score = data["data"]["abuseConfidenceScore"]
    reports = data["data"]["totalReports"]

    risk = calculate_risk(score)

    return {
        "ip": ip,
        "score": score,
        "reports": reports,
        "risk": risk
    }


if __name__ == "__main__":

    test_ip = "185.220.101.5"

    result = check_ip(test_ip)

    print("\nThreat Intelligence Report\n")

    print("IP:", result["ip"])
    print("Abuse Confidence Score:", result["score"])
    print("Total Reports:", result["reports"])
    print("Risk Level:", result["risk"])