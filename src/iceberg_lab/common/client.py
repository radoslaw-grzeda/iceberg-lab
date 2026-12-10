import boto3
from iceberg_lab.common.config import S3Config

def build_s3_client(s3_config: S3Config):
    ''' Build a S3 client for operations on S3.
    
    Args:
        config: S3 configuration
    Returns:
        boto3.client: S3 client
    '''
    return boto3.client(
        's3',
        endpoint_url=s3_config.endpoint_url,
        aws_access_key_id=s3_config.access_key_id,
        aws_secret_access_key=s3_config.secret_access_key,
        region_name=s3_config.region_name
    )