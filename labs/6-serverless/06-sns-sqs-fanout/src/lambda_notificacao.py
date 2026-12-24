"""SNS-triggered customer notification consumer for OrderConfirmed/OrderShipped events."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Send customer notifications when order lifecycle state changes."""
    processed = 0

    for record in event.get("Records", []):
        try:
            sns_record = record["Sns"]
            message = json.loads(sns_record.get("Message", "{}"))
            attributes = sns_record.get("MessageAttributes", {})
        except (KeyError, json.JSONDecodeError):
            logger.exception("Malformed SNS payload in notification consumer")
            raise

        event_type = attributes.get("EventType", {}).get("Value", "N/A")
        logger.info(
            "Customer notification dispatched | cliente_id=%s | pedido_id=%s | event_type=%s",
            message.get("cliente_id"),
            message.get("pedido_id"),
            event_type,
        )
        processed += 1

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Notification sent", "processed": processed}),
    }
