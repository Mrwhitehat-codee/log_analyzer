# SSH Brute-Force Log Analyzer

A Python tool that parses Linux auth logs and detects failed SSH login attempts
using Regex, extracting source IPs and target ports into a structured report.

## How it works
1. Reads a log file line by line
2. Filters lines containing "Failed"
3. Extracts timestamp, source IP, and port via Regex
4. Writes results to `security_report.txt`

## Usage
```bash
python log_analyzer.py
