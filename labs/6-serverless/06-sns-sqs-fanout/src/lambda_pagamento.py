"""SNS-triggered payment consumer for CreditCard and Boleto OrderPlaced events."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Process order payments filtered by SNS PaymentType message attribute."""
    processed = 0

    for record in event.get("Records", []):
        try:
            sns_record = record["Sns"]
            message = json.loads(sns_record.get("Message", "{}"))
            attributes = sns_record.get("MessageAttributes", {})
        except (KeyError, json.JSONDecodeError):
            logger.exception("Malformed SNS payload in payment consumer")
            raise

        payment_type = attributes.get("PaymentType", {}).get("Value", "N/A")
        logger.info(
            "Payment processed | pedido_id=%s | payment_type=%s",
            message.get("pedido_id"),
            payment_type,
        )
        processed += 1

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Payment processed", "processed": processed}),
    }
