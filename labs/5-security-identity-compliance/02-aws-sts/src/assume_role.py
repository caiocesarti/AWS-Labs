"""Assume an AWS IAM Role via STS and print ephemeral shell export commands."""

from __future__ import annotations

import argparse
import shlex
import sys
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError


def assume_role(
    role_arn: str,
    session_name: str,
    duration_seconds: int,
) -> dict[str, Any]:
    """Call AWS STS AssumeRole and return temporary credentials."""
    sts_client = boto3.client("sts")
    try:
        response = sts_client.assume_role(
            RoleArn=role_arn,
            RoleSessionName=session_name,
            DurationSeconds=duration_seconds,
        )
    except (ClientError, BotoCoreError) as exc:
        print(f"ERROR: Failed to assume role '{role_arn}': {exc}", file=sys.stderr)
        sys.exit(1)

    return response["Credentials"]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AWS STS AssumeRole helper — emits ephemeral temporary credentials."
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
    parser.add_argument(
        "--format",
        choices=("env", "summary"),
        default="env",
        help="Output format: 'env' prints shell export commands; 'summary' masks secrets.",
    )
    args = parser.parse_args()

    if not 900 <= args.duration <= 43200:
        parser.error("--duration must be between 900 and 43200 seconds.")

    creds = assume_role(args.role_arn, args.session_name, args.duration)

    if args.format == "summary":
        access_key = creds["AccessKeyId"]
        masked_key = f"{access_key[:4]}...{access_key[-4:]}"
        print(f"Role assumed successfully: {args.role_arn}")
        print(f"AccessKeyId (masked): {masked_key}")
        print(f"Expiration (UTC):     {creds['Expiration'].isoformat()}")
        return

    # Emit ephemeral env vars (never persist temporary STS tokens in ~/.aws/credentials)
    print("# Run: eval \"$(python assume_role.py --role-arn <ROLE_ARN>)\"")
    print(f"export AWS_ACCESS_KEY_ID={shlex.quote(creds['AccessKeyId'])}")
    print(f"export AWS_SECRET_ACCESS_KEY={shlex.quote(creds['SecretAccessKey'])}")
    print(f"export AWS_SESSION_TOKEN={shlex.quote(creds['SessionToken'])}")
    print(f"# Expires at: {creds['Expiration'].isoformat()}")


if __name__ == "__main__":
    main()
