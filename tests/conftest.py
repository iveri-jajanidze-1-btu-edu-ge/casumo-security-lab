import json
import urllib.error
import urllib.request

import pytest


def parse_response_body(raw):
    if not raw:
        return {}

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw": raw}


@pytest.fixture
def api_request():
    def _request(method, url, data=None, headers=None):
        headers = headers or {}

        body = None
        if data is not None:
            body = json.dumps(data).encode("utf-8")
            headers["Content-Type"] = "application/json"

        req = urllib.request.Request(
            url=url,
            data=body,
            headers=headers,
            method=method,
        )

        try:
            with urllib.request.urlopen(req, timeout=5) as response:
                raw = response.read().decode("utf-8")
                parsed = parse_response_body(raw)
                return response.status, parsed, dict(response.headers)

        except urllib.error.HTTPError as error:
            raw = error.read().decode("utf-8")
            parsed = parse_response_body(raw)
            return error.code, parsed, dict(error.headers)

    return _request


@pytest.fixture(scope="session")
def cached_tokens():
    return {}


@pytest.fixture
def login(api_request, cached_tokens):
    def _login(email, password):
        cache_key = f"{email}:{password}"

        if cache_key in cached_tokens:
            return cached_tokens[cache_key]

        status, body, _ = api_request(
            "POST",
            "http://localhost:3001/api/login",
            {"email": email, "password": password},
        )

        assert status == 200, f"Login failed: status={status}, body={body}"
        assert "token" in body, f"Token missing in response: {body}"

        cached_tokens[cache_key] = body["token"]
        return body["token"]

    return _login


@pytest.fixture
def user_token(login):
    return login("user1@test.com", "UserPass123!")


@pytest.fixture
def admin_token(login):
    return login("admin@test.com", "AdminPass123!")
