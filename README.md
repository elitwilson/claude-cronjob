# Claude Cronjob

Automated daily "yo" messages via Claude Code CLI to configured accounts on weekdays.

## Setup

### 1. Configure OAuth Tokens

Copy the sample config and add your OAuth tokens:

```bash
cp config.sample.json config.json
```

Edit `config.json` and replace the placeholder tokens with your actual Claude Code OAuth tokens for Eli and Charlo accounts.

### 2. Make Script Executable

```bash
chmod +x claude-cronjob.py
```

### 3. Install Launchd Job

Copy the plist to your LaunchAgents directory:

```bash
cp com.etwilson.claude-cronjob.plist ~/Library/LaunchAgents/
```

Load the job:

```bash
launchctl load ~/Library/LaunchAgents/com.etwilson.claude-cronjob.plist
```

### 4. Configure Mac to Wake at 6:55am

Schedule your Mac to wake daily at 6:55am (5 minutes before the job runs):

```bash
sudo pmset repeat wakeorpoweron MTWRF 06:55:00
```

## Usage

### View Logs

Check if the script is running successfully:

```bash
tail -f ~/Library/Logs/claude-cronjob.log
```

Search for a specific date:

```bash
grep "2026-03-24" ~/Library/Logs/claude-cronjob.log
```

### Test Manually

Run the script manually to test:

```bash
python3 claude-cronjob.py
```

### Unload/Reload Launchd Job

If you make changes to the plist:

```bash
launchctl unload ~/Library/LaunchAgents/com.etwilson.claude-cronjob.plist
launchctl load ~/Library/LaunchAgents/com.etwilson.claude-cronjob.plist
```

### Check Job Status

```bash
launchctl list | grep claude-cronjob
```

## How It Works

- **Weekday Check**: Script only runs Monday-Friday
- **Schedule**: Fires at 7:00am daily via launchd
- **Accounts**: Sends "yo" to Eli and Charlo accounts sequentially
- **Logging**: All output goes to `~/Library/Logs/claude-cronjob.log`

## Troubleshooting

If messages aren't sending:

1. Check the log file for errors
2. Verify OAuth tokens are correct in `config.json`
3. Ensure `claude` CLI is in your PATH: `which claude`
4. Test the script manually: `python3 claude-cronjob.py`
5. Check launchd job is loaded: `launchctl list | grep claude-cronjob`
