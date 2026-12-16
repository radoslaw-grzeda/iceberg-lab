from iceberg_lab.sources.nbp.raw_to_iceberg.extract import  extract_from_s3 
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import transform
from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.raw_to_iceberg.load import build_catalog, load_data_to_iceberg
import logging
from iceberg_lab.sources.nbp.api_to_raw.config import NbpConfig
from iceberg_lab.sources.nbp.raw_to_iceberg.errors import NoDataFoundInS3Error, LoadDataToIcebergError

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    )

logger = logging.getLogger(__name__)



def main() -> None:
    config = S3Config()
    nbp_config = NbpConfig()

    try:
        catalog = build_catalog(config)
        file_name, raw_data, data_date = extract_from_s3(config, nbp_config.resolved_date)
        transformed_data = transform(raw_data, file_name)
        load_data_to_iceberg(catalog, config.iceberg_table_name, transformed_data, data_date)
    except NoDataFoundInS3Error as e: 
        logger.error(f'Pipeline failed: {e}')
        raise NoDataFoundInS3Error(f'Pipeline failed: {e}')
    except LoadDataToIcebergError as e:
        logger.error(f'Pipeline failed: {e}')
        raise LoadDataToIcebergError(f'Pipeline failed: {e}')
    except Exception as e:
        logger.error(f'Pipeline failed: {e}')
        raise Exception(f'Pipeline failed: {e}')


if __name__ == "__main__":
    main()
