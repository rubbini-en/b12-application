import hashlib
import hmac
import json
import os
import sys
from datetime import datetime, timezone

import urllib.request

ENDPOINT = "https://b12.io/apply/submission"
SIGNING_SECRET = os.environ["SIGNING_SECRET"]

payload = {
    "action_run_link": os.environ["ACTION_RUN_LINK"],
    "email": "rubbinien@gmail.com",
    "name": "Eduardo Rubbini",
    "repository_link": os.environ["REPOSITORY_LINK"],
    "resume_link": "https://www.linkedin.com/in/eduardo-rubbini/",
    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.") + f"{datetime.now(timezone.utc).microsecond // 1000:03d}Z",
}

body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

signature = hmac.new(SIGNING_SECRET.encode("utf-8"), body, hashlib.sha256).hexdigest()

request = urllib.request.Request(
    ENDPOINT,
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}",
    },
    method="POST",
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

print(result["receipt"])
