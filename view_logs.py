#!/usr/bin/env python3
"""
Pretty print claude-cronjob logs.
"""

import sys
from datetime import datetime
from pathlib import Path

LOG_FILE = Path.home() / "Library" / "Logs" / "claude-cronjob.log"

# ANSI color codes
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"


def colorize_line(line):
    """Add color to log lines based on content."""
    if "Success" in line:
        # Highlight Success in green
        line = line.replace("Success", f"{GREEN}Success{RESET}")
    elif "Error" in line:
        # Highlight Error in red
        line = line.replace("Error", f"{RED}Error{RESET}")

    if "===" in line:
        # Make separator lines bold and blue
        return f"{BOLD}{BLUE}{line}{RESET}"

    # Highlight account names
    line = line.replace("[Eli]", f"{BOLD}[Eli]{RESET}")
    line = line.replace("[Charlo]", f"{BOLD}[Charlo]{RESET}")

    return line


def main():
    """Read and display logs with color formatting."""
    if not LOG_FILE.exists():
        print(f"{YELLOW}No log file found at: {LOG_FILE}{RESET}")
        print(f"{YELLOW}Run the script first to generate logs.{RESET}")
        sys.exit(0)

    # Read and display logs
    try:
        with open(LOG_FILE) as f:
            lines = f.readlines()

        if not lines:
            print(f"{YELLOW}Log file is empty.{RESET}")
            sys.exit(0)

        print(f"\n{BOLD}Claude Cronjob Logs{RESET}")
        print(f"{BLUE}{'=' * 60}{RESET}\n")

        for line in lines:
            print(colorize_line(line.rstrip()))

        print(f"\n{BLUE}{'=' * 60}{RESET}")
        print(f"Total log entries: {len(lines)}")
        print(f"Log file: {LOG_FILE}\n")

    except Exception as e:
        print(f"{RED}Error reading log file: {e}{RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
