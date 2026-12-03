
import argparse

from storage_toolkit.s3_service import (
    create_s3_client,
    get_bucket_details,
    list_buckets,
)


def main():
    parser = argparse.ArgumentParser(
        description="AWS Storage Operations Toolkit"
    )

    parser.add_argument(
        "--profile",
        help="AWS CLI profile to use (optional)",
    )

    parser.add_argument(
        "--region",
        default="eu-west-1",
        help="AWS region (default: eu-west-1)",
    )

    parser.add_argument(
        "--bucket",
        help="Show details for a specific S3 bucket",
    )

    args = parser.parse_args()

    try:
        s3_client = create_s3_client(
            profile_name=args.profile,
            region_name=args.region,
        )

        if args.bucket:
            details = get_bucket_details(
                s3_client, args.bucket
            )

            if details is None:
                print("Unable to retrieve bucket details.")
            else:
                print("\nS3 Bucket Details")
                print("-----------------")
                print(f"Name: {details['name']}")
                print(f"Region: {details['region']}")
                print(
                    "Created: "
                    f"{details['creation_date'].isoformat()}"
                )

            return

        buckets = list_buckets(s3_client)

        if buckets is None:
            print("Unable to retrieve S3 buckets.")
        elif not buckets:
            print("No S3 buckets found.")
        else:
            print("\nS3 Buckets")
            print("----------")

            for bucket in buckets:
                print(f"- {bucket}")

    except Exception as error:
        print(f"Unable to initialise AWS client: {error}")


if __name__ == "__main__":
    main()
