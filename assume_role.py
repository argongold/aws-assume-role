#!/usr/bin/env python3
import boto3
import sys

if len(sys.argv) != 2:
    print("Usage: python assume_role.py <aws_account_number>")
    sys.exit(1)

account_number = sys.argv[1]
role_arn = f"arn:aws:iam::{account_number}:role/OrganizationAccountAccessRole"

sts_client = boto3.client('sts', region_name='us-east-1')

response = sts_client.assume_role(
    RoleArn=role_arn,
    RoleSessionName='keystoneapideploy'
)

credentials = response['Credentials']

with open('set-aws-env', 'w') as f:
    f.write(f"AWS_ACCESS_KEY_ID {credentials['AccessKeyId']}\n")
    f.write(f"AWS_SECRET_ACCESS_KEY {credentials['SecretAccessKey']}\n")
    f.write(f"AWS_SESSION_TOKEN {credentials['SessionToken']}\n")
    f.write(f"AWS_CREDENTIALS_EXPIRATION {credentials['Expiration']}\n")

print(f"aws_access_key_id={credentials['AccessKeyId']}")
print(f"aws_secret_access_key={credentials['SecretAccessKey']}")
print(f"aws_session_token={credentials['SessionToken']}")
print(f"expiration={credentials['Expiration']}")

print("Credentials saved to set-aws-env file")
