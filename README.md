# AWS Storage Operations Toolkit

A Python command-line toolkit for performing read-only AWS S3 storage operations using Boto3.

This project demonstrates practical AWS SDK development, error handling, automated testing, and Python project structure.

## Features

- List S3 buckets accessible to the configured AWS identity.
- List S3 buckets accessible to the configured AWS identity.
- Retrieve an individual bucket's name, creation date, and region.
- Handle AWS service errors, including access-denied responses.
- Run automated tests using mocked AWS responses without modifying real AWS resources.
- Support AWS CLI profiles and configurable AWS regions.

## Technologies

- Python
- AWS SDK for Python (Boto3)
- Amazon S3
- AWS CLI credentials and profiles
- Pytest
- Botocore Stubber
- Git and GitHub

## Project Structure

```text
S3PythonToolkit/
├── src/
│   └── storage_toolkit/
│       ├── __init__.py
│       ├── __main__.py
│       └── s3_service.py
├── tests/
│   └── test_s3_service.py
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt
```

## Setup

### 1. Clone the repository

```powershell
git clone YOUR-REPOSITORY-URL
cd S3PythonToolkit
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install the project

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
```

### 4. Configure AWS credentials

Configure the AWS CLI using your own credentials and the permissions required for the operations you intend to run.

Never commit AWS access keys, secret keys, session tokens, or credential files.

## Usage

List accessible S3 buckets:

```powershell
.\.venv\Scripts\python.exe -m storage_toolkit
```

Inspect an individual bucket:

```powershell
.\.venv\Scripts\python.exe -m storage_toolkit --bucket YOUR-BUCKET-NAME
```

Use a named AWS CLI profile:

```powershell
.\.venv\Scripts\python.exe -m storage_toolkit --profile default
```

Specify a region for the AWS client:

```powershell
.\.venv\Scripts\python.exe -m storage_toolkit --region eu-west-1
```

The bucket-listing operation uses the AWS account permissions available to the configured identity. The bucket-inspection operation retrieves the bucket's creation date and location.

## Testing

Run the automated test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

The tests use Botocore Stubber to simulate AWS responses, including successful results, empty results, and access-denied errors. They do not require creating or deleting real S3 resources.

## Security

- AWS credentials are managed outside the source code.
- Local virtual environments and credential files are excluded from version control.
- The current toolkit performs read-only S3 operations.

## Future Improvements

- Add object listing and metadata inspection.
- Add bucket security and configuration checks.
- Improve structured logging and reporting.
- Add further unit tests and continuous integration.

## Author

**Gary Carroll** — Cloud Support Engineer with 6 years of AWS support experience, specialising in storage and content delivery services.

This project demonstrates practical Python, Boto3, Amazon S3, automated testing, and AWS troubleshooting skills.