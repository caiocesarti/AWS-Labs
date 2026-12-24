"""SNS-triggered inventory consumer for OrderPlaced events."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))


def lambda_handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Reserve stock for items received in SNS OrderPlaced events."""
    processed = 0

    for record in event.get("Records", []):
        try:
            sns_record = record["Sns"]
            message = json.loads(sns_record.get("Message", "{}"))
            attributes = sns_record.get("MessageAttributes", {})
        except (KeyError, json.JSONDecodeError):
            logger.exception("Malformed SNS payload in inventory consumer")
            raise

        event_type = attributes.get("EventType", {}).get("Value", "N/A")
        logger.info(
            "Inventory check | pedido_id=%s | event_type=%s",
            message.get("pedido_id"),
            event_type,
        )

        for item in message.get("itens", []):
            logger.info(
                "Checking stock | produto_id=%s | quantidade=%s",
                item.get("produto_id"),
                item.get("quantidade"),
            )
        processed += 1

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Inventory processed", "processed": processed}),
    }
