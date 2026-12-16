from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.raw_to_iceberg.errors import DownloadRawDataFromS3Error,NoDataFoundInS3Error
from iceberg_lab.common.client import build_s3_client
from datetime import date
import json
import logging

logger = logging.getLogger(__name__)

def extract_from_s3(s3_config: S3Config, date_when : date) -> tuple[str, list[dict], date]:
    ''' Extract raw data from S3 bucket.
    Args:
        s3_config: S3 configuration
        date_when: Date when the data was downloaded. Default is today.
    Returns:
        tuple[str, list[dict], date]: Tuple containing the file name, raw data, and date
    Throws:
        NoDataFoundInS3Error: If no data is found in the S3 bucket
        DownloadRawDataFromS3Error: If error downloading raw data from the S3 bucket
    '''
    s3_client = build_s3_client(s3_config)

    file = s3_client.list_objects(Bucket=s3_config.bucket_name, Prefix=f'{s3_config.prefix}/{date_when.isoformat()}')
    if not file.get('Contents'):
        raise NoDataFoundInS3Error(f'No data found for date {date_when.isoformat()} in S3 bucket {s3_config.bucket_name} with prefix {s3_config.prefix}')
    file_name = file['Contents'][0]['Key']
    try:
        object = s3_client.get_object(Bucket=s3_config.bucket_name, Key=file_name)
        raw_data = json.loads(object.get('Body').read())
        logger.info(f'Downloaded raw data from S3 bucket {s3_config.bucket_name} with prefix {s3_config.prefix} for date {date_when.isoformat()}')
        return file_name, raw_data, date_when
    except Exception as e:
        raise DownloadRawDataFromS3Error(f'Error downloading raw data from S3 bucket {s3_config.bucket_name} with prefix {s3_config.prefix} for date {date_when.isoformat()}') from e
