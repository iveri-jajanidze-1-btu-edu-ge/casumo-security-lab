import json
import time
import urllib.error
import urllib.request

TARGETS = [
    "http://localhost:3000/health",
    "http://localhost:3001/health",
]


def is_ready(url):
    try:
        with urllib.request.urlopen(url, timeout=2) as response:
            body = json.loads(response.read().decode("utf-8"))
            return response.status == 200 and body.get("status") == "ok"
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return False


def main():
    deadline = time.time() + 30

    for url in TARGETS:
        while time.time() < deadline:
            if is_ready(url):
                print(f"Ready: {url}")
                break
            time.sleep(1)
        else:
            raise SystemExit(f"API did not become ready: {url}")


if __name__ == "__main__":
    main()
