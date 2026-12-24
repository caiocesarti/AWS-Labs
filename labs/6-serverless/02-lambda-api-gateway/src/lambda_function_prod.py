"""AWS Lambda function for the PROD stage (Alias: prod / Version 2)."""

from __future__ import annotations

import json
import os
from typing import Any

ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "https://example.com")


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    """Return immutable production message, version, and invoked alias metadata."""
    stage = event.get("requestContext", {}).get("stage", "prod")
    invoked_arn = getattr(context, "invoked_function_arn", "")
    alias = invoked_arn.split(":")[-1] if ":" in invoked_arn else "$LATEST"

    response_body = {
        "message": "Hello from Production environment!",
        "stage": stage,
        "functionVersion": getattr(context, "function_version", "$LATEST"),
        "functionAlias": alias,
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
        },
        "body": json.dumps(response_body, ensure_ascii=False),
    }
