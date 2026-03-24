#!/usr/bin/env python3
"""
Claude CLI automation - sends messages to configured accounts on weekdays.
"""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

# Configuration
SCRIPT_DIR = Path(__file__).parent
CONFIG_FILE = SCRIPT_DIR / "config.json"
LOG_FILE = Path.home() / "Library" / "Logs" / "claude-cronjob.log"


def log(message):
    """Append timestamped message to log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"{timestamp} - {message}\n"

    # Ensure log directory exists
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(LOG_FILE, "a") as f:
        f.write(log_message)


def is_weekday():
    """Check if today is a weekday (Monday=0 through Friday=4)."""
    return datetime.now().weekday() < 5


def send_message(account_name, oauth_token):
    """Send 'yo' message via Claude CLI with specified OAuth token."""
    try:
        env = os.environ.copy()
        env["CLAUDE_CODE_OAUTH_TOKEN"] = oauth_token

        result = subprocess.run(
            ["claude", "-p", "yo"],
            env=env,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            log(f"[{account_name}] Success")
        else:
            error_msg = result.stderr.strip() if result.stderr else "Unknown error"
            log(f"[{account_name}] Error (exit code {result.returncode}): {error_msg}")

    except subprocess.TimeoutExpired:
        log(f"[{account_name}] Error: Command timed out after 30 seconds")
    except FileNotFoundError:
        log(f"[{account_name}] Error: 'claude' command not found in PATH")
    except Exception as e:
        log(f"[{account_name}] Error: {str(e)}")


def main():
    """Main entry point."""
    log("=== Claude Cronjob Started ===")

    # Check if it's a weekday
    if not is_weekday():
        log("Skipping - today is not a weekday")
        return

    # Load config
    if not CONFIG_FILE.exists():
        log(f"Error: Config file not found at {CONFIG_FILE}")
        return

    try:
        with open(CONFIG_FILE) as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        log(f"Error: Failed to parse config file: {e}")
        return
    except Exception as e:
        log(f"Error: Failed to read config file: {e}")
        return

    # Validate config structure
    if "accounts" not in config:
        log("Error: 'accounts' section missing from config")
        return

    # Send messages to each account
    accounts = config["accounts"]
    for account_name, oauth_token in accounts.items():
        if not oauth_token or oauth_token.startswith("your_oauth_token"):
            log(f"[{account_name}] Skipping - token not configured")
            continue

        send_message(account_name, oauth_token)


if __name__ == "__main__":
    main()
