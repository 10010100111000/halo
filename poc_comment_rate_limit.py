import urllib.request
import json

url = "http://127.0.0.1:8090/apis/api.halo.run/v1alpha1/comments"
headers = {'Content-Type': 'application/json'}

data = {
    "subjectRef": {"kind": "Post", "name": "fake-post", "group": "content.halo.run", "version": "v1alpha1"},
    "raw": "Test comment",
    "content": "Test comment content",
    "owner": {
        "displayName": "Attacker",
        "email": "attacker@example.com"
    }
}

count_success = 0
count_429 = 0
for i in range(15):
    try:
        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers)
        res = urllib.request.urlopen(req)
        count_success += 1
    except urllib.error.HTTPError as e:
        if e.code == 429:
            count_429 += 1
        elif e.code == 404:
            pass # ignore, maybe the post doesn't exist but we still hit the limit check
        else:
            pass

print(f"Success/Not429: {count_success}, RateLimited(429): {count_429}")
