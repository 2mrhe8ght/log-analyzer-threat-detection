# Log Analyzer for Threat Detection

A Python and Flask-based security log analysis application that detects suspicious login activities from Linux authentication logs. The project provides a SOC-style dashboard to visualize login events, identify brute-force attacks, generate alerts, and export analysis reports.

## Features

- Upload Linux authentication log files
- Detect successful and failed login attempts
- Identify possible brute-force attacks
- Interactive security dashboard
- Search and filter login events
- Login analytics visualization
- Threat intelligence summary
- Incident summary panel
- Export analysis results to CSV

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Chart.js


## Installation

1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/log-analyzer-threat-detection.git
```

2. Navigate to the project folder

```bash
cd log-analyzer-threat-detection
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the application

```bash
python app.py
```

5. Open your browser

```
http://127.0.0.1:5000
```



## Future Improvements

- Support additional log formats
- Detect more attack patterns
- Generate PDF reports
- Store analysis history
- Deploy the application online