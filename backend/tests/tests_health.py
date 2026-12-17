
import json

from app.handlers.api_handler import lambda_handler


def test_health_endpoint():
    response = lambda_handler(
        {"rawPath": "/health"},
        None
    )

    assert response["statusCode"] == 200

    body = json.loads(response["body"])

    assert body["success"] is True
    assert body["application"] == "FrostGuard"
    assert body["status"] == "healthy"
