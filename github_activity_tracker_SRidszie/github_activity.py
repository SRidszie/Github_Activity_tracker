import requests
from collections import defaultdict, Counter
import json
from datetime import datetime

GITHUB_API_EVENTS = "https://api.github.com/users/{username}/events/public"

def fetch_user_events(username, max_pages=5):
    events = []
    for page in range(1, max_pages + 1):
        url = f"{GITHUB_API_EVENTS.format(username=username)}?page={page}&per_page=100"
        resp = requests.get(url)
        if resp.status_code != 200:
            print(f"Error fetching events: {resp.status_code}")
            break
        data = resp.json()
        if not data:
            break
        events.extend(data)
    return events

def process_events(events, username):
    repo_events = defaultdict(list)
    repo_ownership = {}

    for event in events:
        repo_name = event['repo']['name']
        event_type = event['type']
        repo_events[repo_name].append(event_type)

    for repo_name in repo_events.keys():
        owner, _ = repo_name.split('/')
        repo_ownership[repo_name] = (owner.lower() == username.lower())

    summary = []
    for repo_name, events_list in repo_events.items():
        top_events = [e for e, _ in Counter(events_list).most_common(3)]
        summary.append({
            "repo": repo_name,
            "top_3_events": top_events,
            "owned_by_user": repo_ownership[repo_name],
            "total_events_count": len(events_list)
        })
    return summary

def generate_report(username, summary):
    report = {
        "username": username,
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "repos": summary
    }
    return report

def save_report(report, filename="github_activity_report.json"):
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
    print(f"Report saved to {filename}")

def main():
    username = input("Enter GitHub username: ").strip()
    print(f"Fetching events for {username}...")
    events = fetch_user_events(username)
    
    if not events:
        print("No recent events found for this user.")
        return

    summary = process_events(events, username)
    report = generate_report(username, summary)
    save_report(report)

if __name__ == "__main__":
    main()
