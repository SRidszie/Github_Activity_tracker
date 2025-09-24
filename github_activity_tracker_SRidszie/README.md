# GitHub Activity Tracker

## Description
This script fetches public GitHub events for a user, summarizes their activity per repo, identifies top 3 event types, and flags repos they own. Outputs a JSON report.

## Setup
1. Clone repo:
   ```bash
   git clone <repo-url>
   cd github_activity_tracker_SRidszie
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script:
```bash
python github_activity.py
```

Enter GitHub username when prompted.  

The report will be saved as `example_output_SRidszie.json`.

## Example Output
See `example_output_SRidszie.json`.
