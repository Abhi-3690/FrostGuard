
import json


def lambda_handler(event, context):
    """
    FrostGuard API Lambda entry point.
    Initial health endpoint; Member 1 will extend this.
    """

    path = event.get("rawPath", "/health")

    if path == "/health":
        body = {
            "success": True,
            "application": "FrostGuard",
            "status": "healthy",
            "version": "1.0.0"
        }

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(body)
        }

    return {
        "statusCode": 404,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "success": False,
            "message": "Endpoint not found"
        })
    }
