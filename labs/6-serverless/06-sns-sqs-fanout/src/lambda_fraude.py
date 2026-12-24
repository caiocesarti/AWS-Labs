"""SQS-triggered fraud analysis consumer for high-value orders (> 500)."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Process filtered SNS->SQS messages for high-value order risk analysis."""
    processed = 0

    for record in event.get("Records", []):
        try:
            sqs_body = json.loads(record["body"])
            sns_message = json.loads(sqs_body.get("Message", "{}"))
            sns_attributes = sqs_body.get("MessageAttributes", {})
        except (KeyError, json.JSONDecodeError):
            logger.exception("Malformed SQS/SNS envelope in fraud consumer")
            raise

        transaction_val = sns_attributes.get("TransactionValue", {}).get("Value", "N/A")
        logger.info(
            "Fraud analysis started | pedido_id=%s | transaction_value=%s",
            sns_message.get("pedido_id"),
            transaction_val,
        )
        processed += 1

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Fraud analysis completed", "processed": processed}),
    }
