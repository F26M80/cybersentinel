import time
from core.log_analyzer import main

print("🔍 CyberSentinel Monitor Started...\n")

while True:
    print("Scanning logs...\n")

    try:
        main()
    except Exception as e:
        print("Error:", e)

    time.sleep(10)