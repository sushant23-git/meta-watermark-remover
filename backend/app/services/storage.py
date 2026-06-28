"""S3 and cloud storage service"""

import logging
import boto3
from typing import Optional

logger = logging.getLogger(__name__)


class StorageService:
    """Handle S3 and object storage operations"""

    def __init__(self, endpoint_url: str, access_key: str, secret_key: str, bucket: str, region: str):
        self.s3_client = boto3.client(
            "s3",
            endpoint_url=endpoint_url if endpoint_url != "https://s3.amazonaws.com" else None,
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
        )
        self.bucket = bucket

    async def upload_file(self, local_path: str, object_key: str) -> str:
        """
        Upload file to S3.
        
        Returns S3 object key.
        """
        self.s3_client.upload_file(local_path, self.bucket, object_key)
        logger.info(f"Uploaded {local_path} to s3://{self.bucket}/{object_key}")
        return object_key

    async def get_signed_url(self, object_key: str, expiration: int = 3600) -> str:
        """
        Generate signed URL for file download.
        """
        url = self.s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": self.bucket, "Key": object_key},
            ExpiresIn=expiration,
        )
        return url

    async def delete_file(self, object_key: str):
        """
        Delete file from S3.
        """
        self.s3_client.delete_object(Bucket=self.bucket, Key=object_key)
        logger.info(f"Deleted s3://{self.bucket}/{object_key}")
