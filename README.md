# 🛡 Enterprise SOC Security Log Analyzer

A Python-based Security Operations Center (SOC) dashboard that analyzes system log files to detect suspicious activities, failed login attempts, brute-force attacks, and potentially malicious IP addresses.

The application provides an interactive web-based dashboard built with Streamlit, enabling security analysts to upload log files, monitor security incidents, classify threat severity, and generate reports for incident investigation.

---

## 📸 Project Overview

The Security Log Analyzer automates log analysis by:

- Reading system log files
- Detecting failed login attempts
- Identifying suspicious IP addresses
- Classifying security incidents by severity
- Displaying security alerts in a SOC-style dashboard
- Generating structured reports for analysis

---

## 🚀 Features

### 📂 Log File Analysis
- Upload `.log` or `.txt` files
- Automatic log parsing using Regular Expressions (Regex)
- Supports authentication and login event analysis

### 🚨 Threat Detection
- Failed login detection
- Suspicious IP tracking
- Brute-force attack identification
- Event frequency monitoring

### 📊 SOC Dashboard
- Enterprise-style Security Operations Center interface
- Security metrics overview
- Incident monitoring dashboard
- Threat severity classification

### 💻 Security Event Console
- Displays detected security events
- Simulates SOC analyst monitoring view
- Highlights suspicious activity

### 📁 Reporting
- JSON security report generation
- CSV report export
- Security incident summaries

---

## 🏗 Project Structure

```text
Security-Log-Analyzer/
│
├── app.py
├── analyzer.py
├── sample.log
├── requirements.txt
├── README.md
│
├── reports/
│   └── report.csv
│
└── screenshots/
    └── dashboard.png
```

---

## ⚙️ Technologies Used

- Python
- Streamlit
- Regular Expressions (Regex)
- File Handling
- CSV Reporting
- Collections (Counter)

---

## 🔄 Workflow

1. User uploads a log file.
2. Application reads and processes log entries.
3. Failed login events are identified.
4. Suspicious IP addresses are extracted.
5. Event frequencies are calculated.
6. Threat severity is determined.
7. Security alerts are displayed.
8. Reports are generated for analysis.

---

## 🚨 Threat Severity Classification

| Failed Attempts | Severity |
|---------------|----------|
| 1 - 2 | 🟡 Medium |
| 3 - 4 | 🟠 High |
| 5+ | 🔴 Critical |

---

## 📊 Dashboard Components

### System Security Overview
Displays:
- Total Logs
- Failed Login Attempts
- Successful Logins

### Security Incident Dashboard
Displays:
- Suspicious IP Addresses
- Threat Severity
- Investigation Status

### Security Event Console
Displays:
- Real-time style security alerts
- Brute-force attack notifications

### Raw Security Report
Displays:
- Complete JSON forensic report

---

## 🧪 Sample Security Events

Example log entry:

```text
Jan 10 10:15:01 login failed user=admin ip=192.168.1.10
```

Detected information:

- Failed Login Attempt
- User: admin
- Source IP: 192.168.1.10

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/cybernayeem26/security-log-analyzer.git
cd security-log-analyzer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📋 Requirements

Create a `requirements.txt` file:

```txt
streamlit
```

Install using:

```bash
pip install -r requirements.txt
```

---

## 🎯 Use Cases

- Security Operations Center (SOC) Monitoring
- Log Analysis
- Brute Force Attack Detection
- Security Awareness Demonstrations
- Cybersecurity Learning Projects
- Incident Investigation Practice

---

## 🔮 Future Enhancements

- Real-time Log Monitoring
- Email Alert Notifications
- IP Geolocation Tracking
- Attack Timeline Visualization
- PDF Report Generation
- Docker Deployment
- Threat Intelligence Integration

---

## 👨‍💻 Author

**Nayeem Ahmed**

Cybersecurity Enthusiast | SOC Analyst Aspirant | Ethical Hacking Learner

---

## ⭐ Project Highlights

✔ Log File Analysis  
✔ Brute Force Detection  
✔ Suspicious IP Tracking  
✔ SOC Dashboard Interface  
✔ Security Event Console  
✔ JSON & CSV Reporting  
✔ Enterprise-Style UI  

---

### If you find this project useful, consider giving it a ⭐ on GitHub.