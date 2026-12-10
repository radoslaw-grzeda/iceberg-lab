from botocore.exceptions import ClientError
import boto3
from datetime import date, datetime
from iceberg_lab.sources.nbp.api_to_raw.errors import S3BucketCreationError, S3ObjectCreationError
from iceberg_lab.common.config import S3Config
from iceberg_lab.common.config import S3Config
import logging


logger = logging.getLogger(__name__)

def _build_s3_client(config: S3Config) -> boto3.client:
    ''' Build a S3 client for operations on S3.
    
    Args:
        config: S3 configuration
    Returns:
        boto3.client: S3 client
    '''

    return boto3.client(
        's3',
        endpoint_url=config.endpoint_url,
        aws_access_key_id=config.access_key_id,
        aws_secret_access_key=config.secret_access_key,
        region_name=config.region_name,
    )


def _ensure_bucket_exists(s3_client: boto3.client, config: S3Config) -> None:
    '''Make bucket path for todays data if not exits
    Args:
        s3_client: S3 client
        config: S3 configuration
    '''

    try:
        s3_client.head_bucket(Bucket=config.bucket_name)
    except ClientError as e:
        if e.response['Error']['Code'] in ('404','403','NoSuchBucket'):
            s3_client.create_bucket(Bucket=config.bucket_name)
            logger.info(f'Bucket {config.bucket_name} created')
        else:
            raise S3BucketCreationError(f'Error creating bucket {config.bucket_name}: {e}')


def put_object_to_s3(body: bytes, config: S3Config) -> str:
    '''Put object to S3
    Args:
        body: Body of the object
    Returns:
        str: Key of the object
    '''
    today = date.today().strftime("%Y-%m-%d")
    timestamp = datetime.now().strftime("%H:%M:%S")
    key = f'{config.prefix}/{today}/rates_{timestamp}.json'
    s3_client = _build_s3_client(config)
    _ensure_bucket_exists(s3_client, config)
    try:
        s3_client.put_object(Bucket=config.bucket_name, Key=key, Body=body)
    except ClientError as e:
        raise S3ObjectCreationError(f'Error creating object {key}: {e}')

    return key
