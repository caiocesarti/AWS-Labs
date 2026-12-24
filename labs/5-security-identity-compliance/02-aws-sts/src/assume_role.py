"""Assume an AWS IAM Role via STS and verify identity using an in-memory session.

Never writes or prints raw temporary secrets (SecretAccessKey / SessionToken)
to stdout or ~/.aws/credentials, preventing accidental log or terminal exposure.
"""

from __future__ import annotations

import argparse
import sys
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError


def assume_role_and_verify(
    role_arn: str,
    session_name: str,
    duration_seconds: int,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Assume the target IAM Role and validate the ephemeral session via GetCallerIdentity."""
    sts_client = boto3.client("sts")
    try:
        assumed = sts_client.assume_role(
            RoleArn=role_arn,
            RoleSessionName=session_name,
            DurationSeconds=duration_seconds,
        )
        creds = assumed["Credentials"]

        # Build an in-memory boto3 Session without persisting or printing secrets
        ephemeral_session = boto3.Session(
            aws_access_key_id=creds["AccessKeyId"],
            aws_secret_access_key=creds["SecretAccessKey"],
            aws_session_token=creds["SessionToken"],
        )
        identity = ephemeral_session.client("sts").get_caller_identity()
    except (ClientError, BotoCoreError) as exc:
        print(f"ERROR: Failed to assume or verify role '{role_arn}': {exc}", file=sys.stderr)
        sys.exit(1)

    return creds, identity


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AWS STS AssumeRole helper — validates temporary credentials safely in memory."
    )
    parser.add_argument(
        "--role-arn",
        required=True,
        help="Target IAM Role ARN (e.g., arn:aws:iam::123456789012:role/ReadOnlyAuditRole)",
    )
    parser.add_argument(
        "--session-name",
        default="TemporaryAuditSession",
        help="STS RoleSessionName (default: TemporaryAuditSession)",
    )
    parser.add_argument(
        "--duration",
        type=int,
        default=3600,
        help="Session duration in seconds (900-43200, default: 3600)",
    )
    args = parser.parse_args()

    if not 900 <= args.duration <= 43200:
        parser.error("--duration must be between 900 and 43200 seconds.")

    creds, identity = assume_role_and_verify(
        args.role_arn,
        args.session_name,
        args.duration,
    )

    print("Temporary STS session verified successfully (secrets kept strictly in memory):")
    print(f"  Assumed ARN: {identity['Arn']}")
    print(f"  Account ID:  {identity['Account']}")
    print(f"  Expiration:  {creds['Expiration'].isoformat()}")


if __name__ == "__main__":
    main()
