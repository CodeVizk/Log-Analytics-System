# Log Analytics System

A beginner-friendly Python project that processes unstructured server log files, stores parsed logs in a SQLite database, and generates basic analytics and visualizations for monitoring system activity.

The project demonstrates:

* log parsing using Regex
* structured storage using SQLite
* analytics using Pandas
* visualization using Matplotlib

---

# Features

* Parses log entries from a text file
* Extracts timestamps, log levels, and messages
* Stores structured logs in SQLite
* Analyzes log distribution by level
* Generates visual reports and charts

Supported log levels:

* `INFO`
* `WARNING`
* `ERROR`

---

# Project Workflow

```text
Log File → Regex Parser → SQLite Database → Pandas Analytics → Visualization
```

---

# Project Structure

```text
Log-Analytics-System/
├── analytics.py        # Generates analytics and charts
├── database.py         # Creates SQLite database and logs table
├── main.py             # Reads logs and inserts parsed data into database
├── parser.py           # Regex-based log parser
├── logs/
│   └── app.log         # Sample log file
├── database/
│   └── logs.db         # SQLite database
├── charts/
│   └── log_levels.png  # Generated chart
└── README.md
```

---

# Technologies Used

* Python
* Regex
* SQLite
* Pandas
* Matplotlib
* SQL

---

# Setup Instructions

## 1. Clone Repository

```powershell
git clone https://github.com/CodeVizk/Log-Analytics-System.git
cd Log-Analytics-System
```

---

## 2. Install Dependencies

```powershell
pip install pandas matplotlib
```

---

# How To Run

## Step 1 — Create Database

```powershell
python database.py
```

---

## Step 2 — Insert Log Data

```powershell
python main.py
```

---

## Step 3 — Generate Analytics Chart

```powershell
python analytics.py
```

The generated chart will be saved in:

```text
charts/log_levels.png
```

---

# Sample Output

```text
     level  total
0    ERROR      2
1     INFO      3
2  WARNING      1
```

---

# Future Improvements

Possible enhancements:

* Real-time log monitoring
* Streamlit dashboard
* Live alerts for high error rates
* CSV export support
* Advanced log filtering

---

# Learning Outcomes

This project helped in understanding:

* Regex-based text parsing
* Structured vs unstructured data
* SQLite database operations
* SQL analytics queries
* Basic data visualization workflows

