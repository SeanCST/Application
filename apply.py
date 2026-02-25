import json
import hashlib
import hmac
import os
import datetime
import requests

# Generate current timestamp in ISO 8601 format with milliseconds and Z
timestamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'

# Construct repository link and action run link from environment variables
github_server_url = os.environ.get('GITHUB_SERVER_URL', 'https://github.com')
github_repository = os.environ.get('GITHUB_REPOSITORY', 'username/repo')  # fallback for local testing
github_run_id = os.environ.get('GITHUB_RUN_ID', '123456')  # fallback

repository_link = f"{github_server_url}/{github_repository}"
action_run_link = f"{repository_link}/actions/runs/{github_run_id}"

# Payload dictionary with keys in alphabetical order
payload = {
    "action_run_link": action_run_link,
    "email": "seancst.x@gmail.com",
    "name": "Enwei Xiao",
    "repository_link": repository_link,
    "resume_link": "https://www.linkedin.com/in/enweixiao",
    "timestamp": timestamp
}

# Compact JSON string
json_str = json.dumps(payload, separators=(',', ':'))

# Compute HMAC-SHA256 signature
secret = b'hello-there-from-b12'
signature = hmac.new(secret, json_str.encode('utf-8'), hashlib.sha256).hexdigest()

# Headers
headers = {
    'X-Signature-256': f'sha256={signature}',
    'Content-Type': 'application/json'
}

# POST request
url = 'https://b12.io/apply/submission'
response = requests.post(url, data=json_str, headers=headers)

if response.status_code == 200:
    data = response.json()
    print(data['receipt'])
else:
    print(f"Error: {response.status_code} - {response.text}")