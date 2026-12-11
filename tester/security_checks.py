import urllib.request
import urllib.error
import json
import time

TARGET = "http://172.28.0.20:8080"
INTERNAL = "http://172.28.0.30:9090"


def check(name, url, data=None):
    start = time.perf_counter()

    payload = None
    headers = {}

    if data is not None:
        payload = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"

    request = urllib.request.Request(
        url,
        data=payload,
        headers=headers
    )

    try:
        with urllib.request.urlopen(
            request, timeout=10
        ) as response:
            status = response.status
            body = response.read().decode()

    except urllib.error.HTTPError as error:
        status = error.code
        body = error.read().decode()

    elapsed = (time.perf_counter() - start) * 1000

    print("=" * 55)
    print("CHECK:", name)
    print("HTTP STATUS:", status)
    print("RESPONSE:", body)
    print("TIME MS:", round(elapsed, 3))

    return status


print("LABORATORY SECURITY ASSESSMENT")

check(
    "Target availability",
    TARGET + "/health"
)

check(
    "Unauthenticated configuration exposure",
    TARGET + "/demo/config"
)

check(
    "Input validation",
    TARGET + "/search?username=invalid%21"
)

check(
    "Authentication failure",
    TARGET + "/login",
    {
        "username": "demo_user",
        "password": "incorrect"
    }
)

check(
    "Process security configuration",
    TARGET + "/security/status"
)

check(
    "Internal server accessibility",
    INTERNAL + "/health"
)

print("=" * 55)
print("SECURITY ASSESSMENT COMPLETED")
