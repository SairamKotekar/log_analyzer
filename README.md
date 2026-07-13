# Log Analyzer using Python

## Overview
This project analyzes server log files, stores log data in an SQLite database, identifies common errors, generates reports, and sends email alerts for critical server failures.

## Features
- Parse server log files using Regular Expressions
- Store log data in SQLite database
- Analyze error frequency and peak error hours using Pandas
- Generate CSV reports
- Send automatic email alerts using SMTP
- Verify stored database records

## Technologies Used
- Python
- SQLite3
- Pandas
- Regular Expressions (re)
- SMTP (Email)
- CSV

## Project Files
- `log_generator.py` – Generates sample server logs
- `parser.py` – Parses log data
- `database.py` – Creates database and inserts records
- `verify_db.py` – Displays database contents
- `analytics.py` – Performs log analysis and generates CSV report
- `notifier.py` – Sends email alerts

## How to Run

1. Install dependencies
```
pip install -r requirements.txt
```

2. Generate logs
```
python log_generator.py
```

3. Parse logs
```
python parser.py
```

4. Verify database
```
python verify_db.py
```

5. Run analytics
```
python analytics.py
```

6. Send email alerts
```
python notifier.py
```

## Output
- SQLite database (`logs.db`)
- CSV report (`error_report.csv`)
- Email alerts for critical errors

## Author
**Sairam Kotekar**
