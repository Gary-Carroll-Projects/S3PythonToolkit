from datetime import datetime, timezone

import boto3
from botocore.stub import Stubber

from storage_toolkit.s3_service import (
    get_bucket_details,
    list_buckets,
)


def create_test_client():
    """Create an S3 client with dummy credentials."""

    return boto3.client(
        "s3",
        region_name="eu-west-1",
        aws_access_key_id="testing",
        aws_secret_access_key="testing",
    )


def test_list_buckets_returns_names():
    client = create_test_client()

    response = {
        "Buckets": [
            {
                "Name": "portfolio-test-bucket",
                "CreationDate": datetime(
                    2026, 1, 1, tzinfo=timezone.utc
                ),
            }
        ],
        "Owner": {
            "DisplayName": "test",
            "ID": "test-owner",
        },
    }

    with Stubber(client) as stubber:
        stubber.add_response(
            "list_buckets",
            response,
            expected_params={},
        )

        result = list_buckets(client)

    assert result == ["portfolio-test-bucket"]


def test_list_buckets_returns_empty_list():
    client = create_test_client()

    response = {
        "Buckets": [],
        "Owner": {
            "DisplayName": "test",
            "ID": "test-owner",
        },
    }

    with Stubber(client) as stubber:
        stubber.add_response(
            "list_buckets",
            response,
            expected_params={},
        )

        result = list_buckets(client)

    assert result == []


def test_list_buckets_handles_access_denied(capsys):
    client = create_test_client()

    with Stubber(client) as stubber:
        stubber.add_client_error(
            "list_buckets",
            service_error_code="AccessDenied",
            service_message="Access denied",
            http_status_code=403,
            expected_params={},
        )

        result = list_buckets(client)

    assert result is None
    assert "AccessDenied" in capsys.readouterr().out

def test_get_bucket_details_returns_details():
    client = create_test_client()

    creation_date = datetime(
        2026, 1, 1, tzinfo=timezone.utc
    )

    list_response = {
        "Buckets": [
            {
                "Name": "portfolio-test-bucket",
                "CreationDate": creation_date,
            }
        ],
        "Owner": {
            "DisplayName": "test",
            "ID": "test-owner",
        },
    }

    location_response = {
        "LocationConstraint": "eu-west-1"
    }

    with Stubber(client) as stubber:
        stubber.add_response(
            "list_buckets",
            list_response,
            expected_params={},
        )

        stubber.add_response(
            "get_bucket_location",
            location_response,
            expected_params={
                "Bucket": "portfolio-test-bucket"
            },
        )

        result = get_bucket_details(
            client, "portfolio-test-bucket"
        )

    assert result == {
        "name": "portfolio-test-bucket",
        "creation_date": creation_date,
        "region": "eu-west-1",
    }


def test_get_bucket_details_returns_none_when_not_found(
    capsys,
):
    client = create_test_client()

    response = {
        "Buckets": [],
        "Owner": {
            "DisplayName": "test",
            "ID": "test-owner",
        },
    }

    with Stubber(client) as stubber:
        stubber.add_response(
            "list_buckets",
            response,
            expected_params={},
        )

        result = get_bucket_details(
            client, "missing-test-bucket"
        )

    assert result is None
    assert "Bucket not found" in capsys.readouterr().out


def test_get_bucket_details_handles_access_denied(
    capsys,
):
    client = create_test_client()

    with Stubber(client) as stubber:
        stubber.add_client_error(
            "list_buckets",
            service_error_code="AccessDenied",
            service_message="Access denied",
            http_status_code=403,
            expected_params={},
        )

        result = get_bucket_details(
            client, "portfolio-test-bucket"
        )

    assert result is None
    assert "AccessDenied" in capsys.readouterr().out
