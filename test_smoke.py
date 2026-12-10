import smoke


def test_safe_json_redacts_common_secret_fields():
    payload = {
        "api_key": "private-api-key",
        "authorization": "Bearer private-token",
        "password": "private-password",
        "provider": {"access_token": "private-access-token"},
        "public": "visible",
    }

    assert smoke._safe_json(payload) == {
        "api_key": "[REDACTED]",
        "authorization": "[REDACTED]",
        "password": "[REDACTED]",
        "provider": {"access_token": "[REDACTED]"},
        "public": "visible",
    }
