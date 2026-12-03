import boto3
from botocore.exceptions import BotoCoreError, ClientError


def create_s3_client(profile_name=None, region_name="eu-west-1"):
    """Create an S3 client using the configured AWS credentials."""

    session = boto3.Session(
        profile_name=profile_name,
        region_name=region_name,
    )

    return session.client("s3")


def list_buckets(s3_client):
    """Return a list of accessible S3 bucket names.

    Returns:
        list[str]: Bucket names when successful.
        None: If the AWS request fails.
    """

    try:
        response = s3_client.list_buckets()

        return [
            bucket["Name"]
            for bucket in response.get("Buckets", [])
        ]

    except ClientError as error:
        code = error.response.get("Error", {}).get(
            "Code", "Unknown"
        )
        print(f"AWS service error: {code}")
        return None

    except BotoCoreError as error:
        print(f"AWS SDK error: {error}")
        return None
    
def get_bucket_details(s3_client, bucket_name):
    """Return basic details for an S3 bucket.

    Returns:
        dict: Bucket name, creation date and region.
        None: If the AWS request fails.
    """
    try:
        response = s3_client.list_buckets()

        for bucket in response.get("Buckets", []):
            if bucket["Name"] == bucket_name:
                location = s3_client.get_bucket_location(
                    Bucket=bucket_name
                )

                region = location.get("LocationConstraint")

                # AWS returns None for buckets in us-east-1.
                if region is None:
                    region = "us-east-1"

                return {
                    "name": bucket["Name"],
                    "creation_date": bucket["CreationDate"],
                    "region": region,
                }

        print(f"Bucket not found or not visible: {bucket_name}")
        return None

    except ClientError as error:
        code = error.response.get("Error", {}).get(
            "Code", "Unknown"
        )
        print(f"AWS service error: {code}")
        return None

    except BotoCoreError as error:
        print(f"AWS SDK error: {error}")
        return None
