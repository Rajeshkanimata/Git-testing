
import requests

# 🔧 Replace these values
GITHUB_TOKEN = "your_personal_access_token"
OWNER = "your_username_or_org"
REPO = "your_repository_name"

# GitHub API endpoint
url = f"https://api.github.com/repos/{OWNER}/{REPO}"

# Headers with authentication
headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

# Data to update repository visibility
data = {
    "private": False   # Set to True to make it private again
}

# Send PATCH request to update repo visibility
response = requests.patch(url, headers=headers, json=data)

if response.status_code == 200:
    print(f"✅ Repository '{REPO}' is now public!")
else:
    print(f"❌ Failed to update repository: {response.status_code}")
    print(response.json())
cd ..
