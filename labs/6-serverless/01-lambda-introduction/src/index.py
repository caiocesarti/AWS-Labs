"""AWS Lambda thumbnail generator triggered by Amazon S3 ObjectCreated events."""

from __future__ import annotations

import logging
import os
import tempfile
from pathlib import Path
from typing import Any
from urllib.parse import unquote_plus

import boto3
from botocore.exceptions import ClientError
from PIL import Image

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

s3_client = boto3.client("s3")
THUMBNAIL_SIZE = (128, 128)


def resize_image(source_path: Path, target_path: Path) -> None:
    """Create a 128x128 thumbnail preserving aspect ratio."""
    with Image.open(source_path) as image:
        image.thumbnail(THUMBNAIL_SIZE)
        image.save(target_path)


def handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Download uploaded S3 images, resize in an isolated temp dir, and upload thumbnails."""
    processed = 0

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        raw_key = record["s3"]["object"]["key"]
        key = unquote_plus(raw_key)
        safe_filename = Path(key).name
        dest_bucket = os.environ.get("DEST_BUCKET", f"{bucket}-resized")

        if not safe_filename:
            logger.warning("Skipping empty object key: %s", raw_key)
            continue

        # TemporaryDirectory guarantees cleanup in /tmp across warm Lambda invocations
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            download_path = tmp_path / safe_filename
            upload_path = tmp_path / f"resized-{safe_filename}"

            try:
                s3_client.download_file(bucket, key, str(download_path))
                resize_image(download_path, upload_path)
                s3_client.upload_file(str(upload_path), dest_bucket, key)
                processed += 1
                logger.info("Resized s3://%s/%s -> s3://%s/%s", bucket, key, dest_bucket, key)
            except ClientError:
                logger.exception("Failed processing s3://%s/%s", bucket, key)
                raise

    return {"statusCode": 200, "processed": processed}
