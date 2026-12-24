"""Scheduled FinOps Lambda to stop or terminate tag-scoped EC2 instances.

Safety controls:
  - Only targets EC2 instances carrying the configured tag (default: AutoShutdown=true).
  - Defaults to ACTION=stop (non-destructive) and DRY_RUN=true unless explicitly overridden.
  - Emits structured logs and handles per-region AWS API errors cleanly.
"""

from __future__ import annotations

import json
import logging
import os
from typing import Any

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

DEFAULT_REGIONS = "us-east-1,us-east-2,us-west-1,us-west-2,sa-east-1"


def _parse_bool(value: str | None, default: bool = True) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def manage_tagged_instances(
    regions: list[str],
    tag_key: str,
    tag_value: str,
    action: str,
    dry_run: bool,
) -> dict[str, list[str]]:
    """Stop or terminate running EC2 instances matching the required FinOps tag."""
    if action not in {"stop", "terminate"}:
        raise ValueError(f"Unsupported ACTION '{action}'. Expected 'stop' or 'terminate'.")

    target_states = ["running"] if action == "stop" else ["running", "stopped"]
    summary: dict[str, list[str]] = {}

    for region in regions:
        ec2 = boto3.client("ec2", region_name=region)
        paginator = ec2.get_paginator("describe_instances")
        filters = [
            {"Name": "instance-state-name", "Values": target_states},
            {"Name": f"tag:{tag_key}", "Values": [tag_value]},
        ]

        instance_ids: list[str] = []
        try:
            for page in paginator.paginate(Filters=filters):
                for reservation in page.get("Reservations", []):
                    for instance in reservation.get("Instances", []):
                        instance_ids.append(instance["InstanceId"])
        except ClientError:
            logger.exception("Failed describing instances in region %s", region)
            continue

        if not instance_ids:
            logger.info("No matching instances in %s", region)
            continue

        logger.info(
            "Action=%s dry_run=%s region=%s instances=%s",
            action,
            dry_run,
            region,
            instance_ids,
        )

        if not dry_run:
            try:
                if action == "stop":
                    ec2.stop_instances(InstanceIds=instance_ids)
                else:
                    ec2.terminate_instances(InstanceIds=instance_ids)
            except ClientError:
                logger.exception("Failed executing %s in region %s", action, region)
                continue

        summary[region] = instance_ids

    return summary


def lambda_handler(_event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """EventBridge scheduled entry point."""
    regions = [
        r.strip()
        for r in os.environ.get("TARGET_REGIONS", DEFAULT_REGIONS).split(",")
        if r.strip()
    ]
    tag_key = os.environ.get("TAG_KEY", "AutoShutdown")
    tag_value = os.environ.get("TAG_VALUE", "true")
    action = os.environ.get("ACTION", "stop").strip().lower()
    dry_run = _parse_bool(os.environ.get("DRY_RUN"), default=True)

    affected = manage_tagged_instances(
        regions=regions,
        tag_key=tag_key,
        tag_value=tag_value,
        action=action,
        dry_run=dry_run,
    )

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "action": action,
                "dryRun": dry_run,
                "tagFilter": f"{tag_key}={tag_value}",
                "affectedInstances": affected,
            }
        ),
    }
