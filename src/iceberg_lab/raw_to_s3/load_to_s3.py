from botocore.exceptions import ClientError
import boto3
from .config import S3Config
from datetime import date
from .errors import S3BucketCreationError, S3ObjectCreationError
config = S3Config()
import logging


logger = logging.getLogger(__name__)

def _build_s3_client() -> boto3.client:
    ''' Build a S3 client for operations on S3.
    
    Returns:
        boto3.client: S3 client
    '''

    return boto3.client(
        's3',
        endpoint_url=config.endpoint_url,
        aws_access_key_id=config.access_key_id,
        aws_secret_access_key=config.secret_access_key,
        region_name=config.region_name
    )


def _ensure_bucket_path_and_object_exists(s3_client: boto3.client) -> str:
    '''Make bucket path for todays data if not exits
    Args:
        s3_client: S3 client
    '''

    today = date.today().strftime("%Y-%m-%d")
    key = f'{config.prefix}/{today}'
    try:
        s3_client.head_bucket(Bucket=config.bucket_name)
    except ClientError as e:
        if e.response['Error']['Code'] in ('404','403','NoSuchBucket'):
            s3_client.create_bucket(Bucket=config.bucket_name)
            logger.info(f'Bucket {config.bucket_name} created')
        else:
            raise S3BucketCreationError(f'Error creating bucket {config.bucket_name}: {e}')
    
    try:
        s3_client.head_object(Bucket=config.bucket_name, Key=key)
    except ClientError as e:
        if e.response['Error']['Code'] in ('404','403','NoSuchKey'):
            s3_client.put_object(Bucket=config.bucket_name, Key=key, Body='[]')
            logger.info(f'Object {key} created')
        else:
            raise S3ObjectCreationError(f'Error creating object {key}: {e}')
    return key

s3_client = _build_s3_client()
print(s3_client.list_buckets())