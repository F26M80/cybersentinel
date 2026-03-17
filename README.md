# 🛡️ CyberSentinel – Real-Time Cybersecurity Monitoring System

## 📌 Overview

CyberSentinel is a real-time cybersecurity monitoring system designed to detect brute-force attacks, analyze threat intelligence, and generate automated alerts.

The system processes log data, identifies suspicious activity, enriches it with external threat intelligence APIs, classifies risk levels, and stores attack history in a database.

## 🚀 Features

* 🔍 Log analysis for brute-force detection
* 🌐 Threat intelligence integration (AbuseIPDB API)
* ⚠️ Risk classification engine
* 🗄️ SQLite database for attack history
* 📊 Web dashboard (Flask)
* 🔄 Real-time monitoring system
* 🚨 Telegram alerting system

## 🧠 Technologies Used

* Python
* Flask
* SQLite
* REST APIs
* Cybersecurity concepts (SIEM, Threat Intelligence)

## 📷 Screenshots

## 📷 Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Telegram Alert
![Alert](screenshots/alert.png)

## ▶️ How to Run

```bash
pip install -r requirements.txt
python -m core.monitor
python web/app.py
```

## 💼 Author

Fabio Menezes
