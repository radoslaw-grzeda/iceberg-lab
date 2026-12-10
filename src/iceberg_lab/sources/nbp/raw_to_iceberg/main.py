from iceberg_lab.sources.nbp.raw_to_iceberg.extract import  extract_from_s3 
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import transform
from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.raw_to_iceberg.load import build_catalog, load_data_to_iceberg
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    )

logger = logging.getLogger(__name__)


config = S3Config()
catalog = build_catalog(config)

def main() -> None:
    ''' Main function '''
    try:
        file_name, raw_data, date_when = extract_from_s3(config)
        transformed_data = transform(raw_data, file_name)
        load_data_to_iceberg(catalog, config.iceberg_table_name, transformed_data, date_when)
    except Exception as e:
        logger.error(f"Error: {e}")
        raise e


if __name__ == "__main__":
    main()