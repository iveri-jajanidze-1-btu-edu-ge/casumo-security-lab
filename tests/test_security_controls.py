def test_vulnerable_api_exposes_idor_and_excessive_data(api_request):
    status_1, user_1, _ = api_request(
        "GET", "http://localhost:3000/api/users/1/profile"
    )
    status_2, user_2, _ = api_request(
        "GET", "http://localhost:3000/api/users/2/profile"
    )

    assert status_1 == 200
    assert status_2 == 200
    assert user_1["id"] == 1
    assert user_2["id"] == 2
    assert "internalRiskScore" in user_2
    assert "kycStatus" in user_2


def test_vulnerable_api_allows_negative_withdrawal_abuse(api_request):
    status, body, _ = api_request(
        "POST",
        "http://localhost:3000/api/withdraw",
        {"userId": 1, "amount": -1000},
    )

    assert status == 200
    assert body["newBalance"] > 100


def test_fixed_api_requires_authentication(api_request):
    status, body, _ = api_request("GET", "http://localhost:3001/api/me/profile")

    assert status == 401
    assert body["error"] == "Unauthorized"


def test_fixed_api_login_works(user_token):
    assert len(user_token) > 20


def test_fixed_api_does_not_expose_internal_fields(api_request, user_token):
    status, body, _ = api_request(
        "GET",
        "http://localhost:3001/api/me/profile",
        headers={"Authorization": f"Bearer {user_token}"},
    )

    assert status == 200
    assert "internalRiskScore" not in body
    assert "kycStatus" not in body
    assert "role" not in body


def test_fixed_api_blocks_normal_user_from_admin_action(api_request, user_token):
    status, body, _ = api_request(
        "POST",
        "http://localhost:3001/api/admin/update-balance",
        {"userId": 1, "balance": 500},
        headers={"Authorization": f"Bearer {user_token}"},
    )

    assert status == 403
    assert body["error"] == "Forbidden"


def test_fixed_api_allows_admin_action(api_request, admin_token):
    status, body, _ = api_request(
        "POST",
        "http://localhost:3001/api/admin/update-balance",
        {"userId": 1, "balance": 500},
        headers={"Authorization": f"Bearer {admin_token}"},
    )

    assert status == 200
    assert body["success"] is True


def test_fixed_api_blocks_negative_withdrawal(api_request, user_token):
    status, body, _ = api_request(
        "POST",
        "http://localhost:3001/api/withdraw",
        {"amount": -50},
        headers={"Authorization": f"Bearer {user_token}"},
    )

    assert status == 400
    assert body["error"] == "Invalid withdrawal amount"


def test_fixed_api_blocks_overdraft_withdrawal(api_request, user_token):
    status, body, _ = api_request(
        "POST",
        "http://localhost:3001/api/withdraw",
        {"amount": 999999},
        headers={"Authorization": f"Bearer {user_token}"},
    )

    assert status == 400
    assert body["error"] in ["Invalid withdrawal amount", "Insufficient balance"]


def test_fixed_api_rejects_tampered_token(api_request):
    forged_token = (
        "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0."
        "eyJ1c2VySWQiOjMsImVtYWlsIjoiYWRtaW5AdGVzdC5jb20iLCJyb2xlIjoiYWRtaW4ifQ."
    )

    status, body, _ = api_request(
        "GET",
        "http://localhost:3001/api/me/profile",
        headers={"Authorization": f"Bearer {forged_token}"},
    )

    assert status == 401
    assert body["error"] == "Unauthorized"


def test_fixed_api_returns_correlation_id(api_request):
    status, _, headers = api_request(
        "GET",
        "http://localhost:3001/health",
        headers={"X-Correlation-ID": "pytest-correlation-001"},
    )

    correlation_header = headers.get("X-Correlation-ID") or headers.get(
        "x-correlation-id"
    )

    assert status == 200
    assert correlation_header == "pytest-correlation-001"
