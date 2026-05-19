# AWS Assume Role

A Python script that assumes the `OrganizationAccountAccessRole` in a target AWS account using STS and outputs temporary credentials.

## What It Does

`assume_role.py` takes an AWS account number, calls `sts:AssumeRole` to assume the `OrganizationAccountAccessRole` in that account, and:

1. Prints the temporary credentials (access key, secret key, session token, expiration) to stdout.
2. Writes them to a `set-aws-env` file in the current directory.

## Prerequisites

- Python 3
- `boto3` installed (`pip install boto3`)
- AWS credentials configured (via environment variables, `~/.aws/credentials`, or an instance profile) with permission to assume the target role.

## Usage

```bash
python assume_role.py <aws_account_number>
```

**Example:**

```bash
python assume_role.py 123456789012
```

## Output

The script creates a `set-aws-env` file with the following format:

```
AWS_ACCESS_KEY_ID <value>
AWS_SECRET_ACCESS_KEY <value>
AWS_SESSION_TOKEN <value>
AWS_CREDENTIALS_EXPIRATION <value>
```

You can source these into your environment as needed for subsequent AWS CLI or SDK calls.
