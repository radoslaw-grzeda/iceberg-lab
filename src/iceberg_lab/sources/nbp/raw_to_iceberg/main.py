from iceberg_lab.sources.nbp.raw_to_iceberg.extract import  extract_from_s3 
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import transform
from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.raw_to_iceberg.load import build_catalog, load_data_to_iceberg
import logging
from iceberg_lab.sources.nbp.api_to_raw.config import NbpConfig

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    )

logger = logging.getLogger(__name__)


config = S3Config()
nbp_config = NbpConfig()
catalog = build_catalog(config)

def main() -> None:
    ''' Main function '''
    try:
        file_name, raw_data, date_date = extract_from_s3(config, nbp_config.resolved_date)
        transformed_data = transform(raw_data, file_name)
        load_data_to_iceberg(catalog, config.iceberg_table_name, transformed_data, date_date)
    except Exception as e:
        logger.error(f"Error: {e}")
        raise e


if __name__ == "__main__":
    main()


FAILED test_load_to_s3.py::test_put_object_to_s3_writes_json_under_date_prefix
FAILED test_load_to_s3.py::test_put_object_to_s3_creates_bucket_when_missing
TypeError: put_object_to_s3() missing 1 required positional argument: 'date_when'