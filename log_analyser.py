import sys
import os
import re
from datetime import datetime

# Use first argument if provided, otherwise default to /var/log/syslog
logfile = sys.argv[1] if len(sys.argv) > 1 else "/var/log/syslog"
output = "log_report.txt"

# Check if the log file exists
if not os.access(logfile, os.R_OK):
    print(f"Error: Cannot read {logfile} (permission denied)", file=sys.stderr)
    sys.exit(1)

# Check if we have permission to read the log file
if not os.access(logfile, os.R_OK):
    print(f"Error: Cannot read {logfile} (permission denied)", file=sys.stderr)
    sys.exit(1)

# Read all the lines from the log file
with open(logfile, "r") as f:
    lines = f.readlines()

# Count errors and warnings using regex
error_lines = [line for line in lines if re.search(r"ERROR", line)]
warn_lines = [line for line in lines if re.search(r"WARNING|WARN", line)]

error_count = len(error_lines)
warn_count = len(warn_lines)

# Build the report
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open(output, "w") as report:
    report.write(f"Log Analysis Report - {timestamp}\n")
    report.write("=================================\n")
    report.write(f"File analysed: {logfile}\n")
    report.write("\n")
    report.write(f"Total ERROR count:    {error_count}\n")
    report.write(f"Total WARNING count:  {warn_count}\n")
    report.write("\n")

    if error_count > 0:
        report.write("Last 10 errors\n")
        for line in error_lines[-10:]:
            report.write(line)
    else:
        report.write("No errors found\n")

    print(f"Report saved to {output}")
    sys.exit(0)